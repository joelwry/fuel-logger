from django.contrib import admin
from .models import FuelPurchase, GeneratorRun, MaintenanceRecord
@admin.register(FuelPurchase)
class FuelPurchaseAdmin(admin.ModelAdmin):
    list_display = ("purchased_on", "user", "fuel_type", "vendor", "quantity_litres", "price_per_litre")
    list_filter = ("fuel_type", "purchased_on")
    search_fields = ("vendor", "user__username")
@admin.register(GeneratorRun)
class GeneratorRunAdmin(admin.ModelAdmin):
    list_display = ("run_date", "user", "purpose", "hours", "fuel_used_litres")
    list_filter = ("run_date",)
@admin.register(MaintenanceRecord)
class MaintenanceRecordAdmin(admin.ModelAdmin):
    list_display = ("service_date", "user", "item", "amount", "next_service_date")
    list_filter = ("service_date",)
