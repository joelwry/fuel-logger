from decimal import Decimal
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import FuelPurchase, GeneratorRun

User = get_user_model()

class LitreVaultTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="owner", password="SafePass123!")
        self.other_user = User.objects.create_user(username="other", password="SafePass123!")
        self.client.force_login(self.user)

    def test_purchase_total_cost_is_derived(self):
        purchase = FuelPurchase.objects.create(user=self.user, vendor="Local station",
            quantity_litres=Decimal("10.00"), price_per_litre=Decimal("1200.00"))
        self.assertEqual(purchase.total_cost, Decimal("12000.0000"))

    def test_dashboard_only_uses_signed_in_users_records(self):
        FuelPurchase.objects.create(user=self.user, vendor="My station", quantity_litres=5, price_per_litre=1000)
        FuelPurchase.objects.create(user=self.other_user, vendor="Other station", quantity_litres=30, price_per_litre=1200)
        response = self.client.get(reverse("tracker:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["purchase_count"], 1)

    def test_user_cannot_edit_another_users_purchase(self):
        purchase = FuelPurchase.objects.create(user=self.other_user, vendor="Private station", quantity_litres=5, price_per_litre=1000)
        response = self.client.get(reverse("tracker:purchase_edit", args=[purchase.pk]))
        self.assertEqual(response.status_code, 404)

    def test_summary_api_is_login_protected(self):
        self.client.logout()
        response = self.client.get(reverse("summary_api"))
        self.assertEqual(response.status_code, 302)
