from decimal import Decimal
from django import forms
from .models import FuelPurchase, GeneratorRun, MaintenanceRecord

class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css = "field-input"
            if isinstance(field.widget, forms.Select): css += " field-select"
            if isinstance(field.widget, forms.Textarea): css += " field-textarea"
            field.widget.attrs["class"] = (field.widget.attrs.get("class", "") + " " + css).strip()

class FuelPurchaseForm(StyledModelForm):
    quantity_litres = forms.DecimalField(min_value=Decimal("0.01"), max_digits=9, decimal_places=2)
    price_per_litre = forms.DecimalField(min_value=Decimal("0.01"), max_digits=10, decimal_places=2)
    class Meta:
        model = FuelPurchase
        fields = ["purchased_on", "fuel_type", "vendor", "quantity_litres", "price_per_litre", "notes"]
        widgets = {"purchased_on": forms.DateInput(attrs={"type": "date"}), "notes": forms.Textarea(attrs={"rows": 3})}

class GeneratorRunForm(StyledModelForm):
    hours = forms.DecimalField(min_value=Decimal("0.01"), max_digits=6, decimal_places=2)
    fuel_used_litres = forms.DecimalField(min_value=Decimal("0.00"), max_digits=8, decimal_places=2)
    class Meta:
        model = GeneratorRun
        fields = ["run_date", "hours", "fuel_used_litres", "purpose", "notes"]
        widgets = {"run_date": forms.DateInput(attrs={"type": "date"}), "notes": forms.Textarea(attrs={"rows": 3})}

class MaintenanceRecordForm(StyledModelForm):
    amount = forms.DecimalField(min_value=Decimal("0.00"), max_digits=10, decimal_places=2)
    class Meta:
        model = MaintenanceRecord
        fields = ["service_date", "item", "amount", "next_service_date", "notes"]
        widgets = {"service_date": forms.DateInput(attrs={"type": "date"}), "next_service_date": forms.DateInput(attrs={"type": "date"}), "notes": forms.Textarea(attrs={"rows": 3})}
