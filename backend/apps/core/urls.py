from django.urls import path

from .admin_views import AdminDashboardAPIView
from .views import health_check


app_name = "core"


urlpatterns = [
    path("health/", health_check, name="health"),
    path("admin/dashboard/", AdminDashboardAPIView.as_view(), name="admin-dashboard"),
]
