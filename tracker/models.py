from decimal import Decimal
from django.conf import settings
from django.db import models
from django.utils import timezone

class FuelPurchase(models.Model):
    FUEL_CHOICES = [("Petrol", "Petrol"), ("Diesel", "Diesel")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="fuel_purchases")
    purchased_on = models.DateField(default=timezone.localdate)
    fuel_type = models.CharField(max_length=12, choices=FUEL_CHOICES, default="Petrol")
    vendor = models.CharField(max_length=120)
    quantity_litres = models.DecimalField(max_digits=9, decimal_places=2)
    price_per_litre = models.DecimalField(max_digits=10, decimal_places=2)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_cost(self):
        return self.quantity_litres * self.price_per_litre

    def __str__(self):
        return f"{self.fuel_type} · {self.quantity_litres} L · {self.purchased_on}"

    class Meta:
        ordering = ["-purchased_on", "-id"]

class GeneratorRun(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="generator_runs")
    run_date = models.DateField(default=timezone.localdate)
    hours = models.DecimalField(max_digits=6, decimal_places=2)
    fuel_used_litres = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal("0.00"))
    purpose = models.CharField(max_length=140)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.purpose} · {self.hours} hours"

    class Meta:
        ordering = ["-run_date", "-id"]

class MaintenanceRecord(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="maintenance_records")
    service_date = models.DateField(default=timezone.localdate)
    item = models.CharField(max_length=140)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    next_service_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item} · {self.service_date}"

    class Meta:
        ordering = ["-service_date", "-id"]
