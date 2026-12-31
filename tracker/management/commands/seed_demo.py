from decimal import Decimal
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone
from tracker.models import FuelPurchase, GeneratorRun, MaintenanceRecord

class Command(BaseCommand):
    help = "Create a disposable demo account and illustrative LitreVault records."
    def handle(self, *args, **options):
        User = get_user_model()
        user, created = User.objects.get_or_create(username="tester", defaults={"email": "tester@example.test", "first_name": "Tester", "last_name": "Account"})
        if created: user.set_password("TesterPass123!"); user.save()
        if FuelPurchase.objects.filter(user=user).exists():
            self.stdout.write(self.style.WARNING("Demo records already exist; no changes made.")); return
        today = timezone.localdate()
        samples = [
            ("Petrol", "Muri Filling Station", "82.00", "₦1,080.00"),
            ("Petrol", "TotalEnergies Ikeja", "45.00", "₦1,065.00"),
            ("Diesel", "Northside Energy", "60.00", "₦1,240.00"),
            ("Petrol", "Muri Filling Station", "55.00", "₦1,090.00"),
        ]
        for i, (fuel, vendor, litres, price) in enumerate(samples):
            FuelPurchase.objects.create(user=user, purchased_on=today.replace(day=max(1, today.day-i*3)), fuel_type=fuel, vendor=vendor,
                quantity_litres=Decimal(litres), price_per_litre=Decimal(price.replace("₦", "").replace(",", "")))
        GeneratorRun.objects.create(user=user, run_date=today, hours=Decimal("3.50"), fuel_used_litres=Decimal("4.20"), purpose="Office hours")
        GeneratorRun.objects.create(user=user, run_date=today, hours=Decimal("2.00"), fuel_used_litres=Decimal("2.40"), purpose="Evening backup")
        MaintenanceRecord.objects.create(user=user, service_date=today, item="Engine oil and filter", amount=Decimal("18500.00"), next_service_date=today.replace(day=min(28, today.day+14)))
        self.stdout.write(self.style.SUCCESS("Demo account created: username tester / password TesterPass123!"))
