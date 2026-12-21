from django.urls import path

from .views import WholesaleApplicationCreateAPIView

app_name = "wholesale"
urlpatterns = [
    path("wholesale/applications/", WholesaleApplicationCreateAPIView.as_view(), name="application-create"),
]
