from django.contrib import admin
from django.urls import path, include
from accounts.views import register_view, login_view, logout_view, dashboard_view
from django.shortcuts import redirect

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", lambda request: redirect("login")), 
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("dashboard/", dashboard_view, name="dashboard"),
    path("climate/", include("climate.urls")),
]
