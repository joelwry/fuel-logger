from decimal import Decimal
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name='FuelPurchase',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('purchased_on', models.DateField(default=django.utils.timezone.localdate)),
                ('fuel_type', models.CharField(choices=[('Petrol', 'Petrol'), ('Diesel', 'Diesel')], default='Petrol', max_length=12)),
                ('vendor', models.CharField(max_length=120)),
                ('quantity_litres', models.DecimalField(decimal_places=2, max_digits=9)),
                ('price_per_litre', models.DecimalField(decimal_places=2, max_digits=10)),
                ('notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='fuel_purchases', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-purchased_on', '-id']},
        ),
        migrations.CreateModel(
            name='GeneratorRun',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('run_date', models.DateField(default=django.utils.timezone.localdate)),
                ('hours', models.DecimalField(decimal_places=2, max_digits=6)),
                ('fuel_used_litres', models.DecimalField(decimal_places=2, default=Decimal('0.00'), max_digits=8)),
                ('purpose', models.CharField(max_length=140)),
                ('notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='generator_runs', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-run_date', '-id']},
        ),
        migrations.CreateModel(
            name='MaintenanceRecord',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('service_date', models.DateField(default=django.utils.timezone.localdate)),
                ('item', models.CharField(max_length=140)),
                ('amount', models.DecimalField(decimal_places=2, max_digits=10)),
                ('next_service_date', models.DateField(blank=True, null=True)),
                ('notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='maintenance_records', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-service_date', '-id']},
        ),
    ]
