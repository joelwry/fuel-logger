from django.urls import path
from . import views
app_name = "tracker"
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("purchases/", views.PurchaseList.as_view(), name="purchases"),
    path("purchases/add/", views.PurchaseCreate.as_view(), name="purchase_add"),
    path("purchases/<int:pk>/edit/", views.PurchaseUpdate.as_view(), name="purchase_edit"),
    path("purchases/<int:pk>/delete/", views.PurchaseDelete.as_view(), name="purchase_delete"),
    path("purchases/export/", views.export_purchases, name="purchase_export"),
    path("runs/", views.RunList.as_view(), name="runs"),
    path("runs/add/", views.RunCreate.as_view(), name="run_add"),
    path("runs/<int:pk>/edit/", views.RunUpdate.as_view(), name="run_edit"),
    path("runs/<int:pk>/delete/", views.RunDelete.as_view(), name="run_delete"),
    path("maintenance/", views.MaintenanceList.as_view(), name="maintenance"),
    path("maintenance/add/", views.MaintenanceCreate.as_view(), name="maintenance_add"),
    path("maintenance/<int:pk>/edit/", views.MaintenanceUpdate.as_view(), name="maintenance_edit"),
    path("maintenance/<int:pk>/delete/", views.MaintenanceDelete.as_view(), name="maintenance_delete"),
]
