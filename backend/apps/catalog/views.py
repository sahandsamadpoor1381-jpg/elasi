from django.db.models import Min, Q
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny

from .models import Product, VehicleMake
from .serializers import ProductSerializer, VehicleMakeSerializer


def product_queryset():
    return (
        Product.objects.filter(status=Product.Status.ACTIVE, category__is_active=True)
        .select_related("category")
        .prefetch_related(
            "collections", "images", "variants__inventory",
            "fitments__vehicle_model__make", "fitments__trim",
        )
    )


class ProductListAPIView(ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = (AllowAny,)

    def get_queryset(self):
        queryset = product_queryset()
        query = self.request.query_params.get("q", "").strip()
        category = self.request.query_params.get("category")
        manufacturer = self.request.query_params.get("manufacturer")
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query)
                | Q(short_description__icontains=query)
                | Q(variants__sku__icontains=query)
                | Q(variants__oem_code__icontains=query)
                | Q(variants__manufacturer__icontains=query)
            )
        if category:
            queryset = queryset.filter(category__slug=category)
        if manufacturer:
            queryset = queryset.filter(variants__manufacturer__iexact=manufacturer)
        make = self.request.query_params.get("make")
        model = self.request.query_params.get("model")
        trim = self.request.query_params.get("trim")
        year = self.request.query_params.get("year")
        if make:
            queryset = queryset.filter(fitments__vehicle_model__make__slug=make)
        if model:
            queryset = queryset.filter(fitments__vehicle_model__slug=model)
        if trim:
            queryset = queryset.filter(Q(fitments__trim__name__iexact=trim) | Q(fitments__trim__isnull=True))
        if year:
            try:
                year_value = int(year)
            except ValueError:
                return queryset.none()
            queryset = queryset.filter(
                Q(fitments__year_from__isnull=True) | Q(fitments__year_from__lte=year_value),
                Q(fitments__year_to__isnull=True) | Q(fitments__year_to__gte=year_value),
            )
        sort = self.request.query_params.get("sort", "newest")
        if sort in {"price_asc", "price_desc"}:
            queryset = queryset.annotate(minimum_price=Min("variants__price_rial"))
            queryset = queryset.order_by("minimum_price" if sort == "price_asc" else "-minimum_price", "name")
        elif sort == "name":
            queryset = queryset.order_by("name")
        else:
            queryset = queryset.order_by("-created_at")
        return queryset.distinct()


class ProductDetailAPIView(RetrieveAPIView):
    serializer_class = ProductSerializer
    permission_classes = (AllowAny,)
    lookup_field = "slug"
    queryset = product_queryset()


class VehicleMakeListAPIView(ListAPIView):
    serializer_class = VehicleMakeSerializer
    permission_classes = (AllowAny,)
    queryset = (
        VehicleMake.objects.filter(is_active=True)
        .prefetch_related("models__trims")
        .order_by("sort_order", "name")
    )
