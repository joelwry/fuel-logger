from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from tracker import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("api/summary/", views.summary_api, name="summary_api"),
    path("api/purchases/", views.purchases_api, name="purchases_api"),
    path("", include("tracker.urls")),
]
