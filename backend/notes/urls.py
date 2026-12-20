from django.urls import path
from .views import (
    HealthCheckView,
    RegisterView,
    LoginView,
    LogoutView,
    MeView,
    notes_stats,
)

urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="health"),
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/logout/", LogoutView.as_view(), name="logout"),
    path("auth/me/", MeView.as_view(), name="me"),
    path("notes/stats/", notes_stats, name="notes-stats"),
]