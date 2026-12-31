import csv
from datetime import date
from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from .forms import FuelPurchaseForm, GeneratorRunForm, MaintenanceRecordForm
from .models import FuelPurchase, GeneratorRun, MaintenanceRecord

class OwnedQuerysetMixin(LoginRequiredMixin):
    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

class OwnerCreateMixin(LoginRequiredMixin):
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class PurchaseList(LoginRequiredMixin, ListView):
    model = FuelPurchase
    template_name = "tracker/purchase_list.html"
    context_object_name = "purchases"
    def get_queryset(self):
        qs = FuelPurchase.objects.filter(user=self.request.user)
        query = self.request.GET.get("q", "").strip()
        if query: qs = qs.filter(vendor__icontains=query) | qs.filter(fuel_type__icontains=query)
        return qs
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["total_spend"] = sum((p.total_cost for p in ctx["purchases"]), Decimal("0.00"))
        return ctx

class PurchaseCreate(OwnerCreateMixin, CreateView):
    model = FuelPurchase; form_class = FuelPurchaseForm; template_name = "tracker/form.html"
    success_url = reverse_lazy("tracker:purchases"); extra_context = {"page_title": "Log a fuel purchase", "page_hint": "Record each delivery or station purchase."}
class PurchaseUpdate(OwnedQuerysetMixin, UpdateView):
    model = FuelPurchase; form_class = FuelPurchaseForm; template_name = "tracker/form.html"
    success_url = reverse_lazy("tracker:purchases"); extra_context = {"page_title": "Edit fuel purchase", "page_hint": "Update the purchase details."}
class PurchaseDelete(OwnedQuerysetMixin, DeleteView):
    model = FuelPurchase; template_name = "tracker/confirm_delete.html";
    success_url = reverse_lazy("tracker:purchases")

class RunList(LoginRequiredMixin, ListView):
    model = GeneratorRun; template_name = "tracker/run_list.html"; context_object_name = "runs"
    def get_queryset(self): return GeneratorRun.objects.filter(user=self.request.user)
class RunCreate(OwnerCreateMixin, CreateView):
    model = GeneratorRun; form_class = GeneratorRunForm; template_name = "tracker/form.html"
    success_url = reverse_lazy("tracker:runs"); extra_context = {"page_title": "Log generator runtime", "page_hint": "Track operating hours and estimated fuel used."}
class RunUpdate(OwnedQuerysetMixin, UpdateView):
    model = GeneratorRun; form_class = GeneratorRunForm; template_name = "tracker/form.html"
    success_url = reverse_lazy("tracker:runs"); extra_context = {"page_title": "Edit generator run"}
class RunDelete(OwnedQuerysetMixin, DeleteView):
    model = GeneratorRun; template_name = "tracker/confirm_delete.html"
    success_url = reverse_lazy("tracker:runs")

class MaintenanceList(LoginRequiredMixin, ListView):
    model = MaintenanceRecord; template_name = "tracker/maintenance_list.html"; context_object_name = "records"
    def get_queryset(self): return MaintenanceRecord.objects.filter(user=self.request.user)
class MaintenanceCreate(OwnerCreateMixin, CreateView):
    model = MaintenanceRecord; form_class = MaintenanceRecordForm; template_name = "tracker/form.html"
    success_url = reverse_lazy("tracker:maintenance"); extra_context = {"page_title": "Add maintenance record", "page_hint": "Keep service costs and next due dates in one place."}
class MaintenanceUpdate(OwnedQuerysetMixin, UpdateView):
    model = MaintenanceRecord; form_class = MaintenanceRecordForm; template_name = "tracker/form.html"
    success_url = reverse_lazy("tracker:maintenance"); extra_context = {"page_title": "Edit maintenance record"}
class MaintenanceDelete(OwnedQuerysetMixin, DeleteView):
    model = MaintenanceRecord; template_name = "tracker/confirm_delete.html"
    success_url = reverse_lazy("tracker:maintenance")

@login_required
def dashboard(request):
    purchases = FuelPurchase.objects.filter(user=request.user)
    runs = GeneratorRun.objects.filter(user=request.user)
    maintenance = MaintenanceRecord.objects.filter(user=request.user)
    spend = sum((p.total_cost for p in purchases), Decimal("0.00"))
    litres = purchases.aggregate(v=Sum("quantity_litres"))["v"] or Decimal("0.00")
    hours = runs.aggregate(v=Sum("hours"))["v"] or Decimal("0.00")
    maintenance_spend = maintenance.aggregate(v=Sum("amount"))["v"] or Decimal("0.00")
    today = timezone.localdate()
    month_start = today.replace(day=1)
    month_purchases = purchases.filter(purchased_on__gte=month_start, purchased_on__lte=today)
    month_spend = sum((p.total_cost for p in month_purchases), Decimal("0.00"))
    recent_purchases = purchases[:5]
    upcoming = maintenance.filter(next_service_date__isnull=False, next_service_date__gte=today).order_by("next_service_date")[:3]
    return render_dashboard(request, {
        "spend": spend, "litres": litres, "hours": hours, "maintenance_spend": maintenance_spend,
        "month_spend": month_spend, "recent_purchases": recent_purchases, "upcoming": upcoming,
        "purchase_count": purchases.count(), "run_count": runs.count(),
    })

def render_dashboard(request, context):
    from django.shortcuts import render
    return render(request, "tracker/dashboard.html", context)

@login_required
def export_purchases(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="litrevault-fuel-purchases.csv"'
    writer = csv.writer(response)
    writer.writerow(["Date", "Fuel type", "Vendor", "Litres", "Price per litre (NGN)", "Total (NGN)", "Notes"])
    for p in FuelPurchase.objects.filter(user=request.user):
        writer.writerow([p.purchased_on, p.fuel_type, p.vendor, p.quantity_litres, p.price_per_litre, p.total_cost, p.notes])
    return response

@login_required
def summary_api(request):
    purchases = FuelPurchase.objects.filter(user=request.user)
    runs = GeneratorRun.objects.filter(user=request.user)
    total_spend = sum((p.total_cost for p in purchases), Decimal("0.00"))
    return JsonResponse({"currency": "NGN", "total_fuel_spend": str(total_spend),
        "litres_purchased": str(purchases.aggregate(v=Sum("quantity_litres"))["v"] or 0),
        "generator_hours": str(runs.aggregate(v=Sum("hours"))["v"] or 0),
        "purchase_records": purchases.count(), "generator_runs": runs.count()})

@login_required
def purchases_api(request):
    rows = FuelPurchase.objects.filter(user=request.user)[:100]
    return JsonResponse({"results": [{"date": str(p.purchased_on), "fuel_type": p.fuel_type, "vendor": p.vendor,
        "litres": str(p.quantity_litres), "unit_price": str(p.price_per_litre), "total": str(p.total_cost)} for p in rows]})
