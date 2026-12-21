from django.urls import path

from .views import ProductDetailAPIView, ProductListAPIView, VehicleMakeListAPIView


app_name = "catalog"


urlpatterns = [
    path(
        "products/",
        ProductListAPIView.as_view(),
        name="product-list",
    ),
    path(
        "vehicles/",
        VehicleMakeListAPIView.as_view(),
        name="vehicle-list",
    ),
    path(
        "products/<slug:slug>/",
        ProductDetailAPIView.as_view(),
        name="product-detail",
    ),
]