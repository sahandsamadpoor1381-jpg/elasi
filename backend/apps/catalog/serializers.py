from django.core.exceptions import ObjectDoesNotExist
from rest_framework import serializers

from .models import (
    Category,
    Collection,
    Product,
    ProductImage,
    ProductVariant,
    ProductFitment,
    VehicleMake,
    VehicleModel,
    VehicleTrim,
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = (
            "name",
            "slug",
        )


class CollectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Collection
        fields = (
            "name",
            "slug",
        )


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = (
            "image",
            "alt_text",
            "sort_order",
            "is_primary",
        )


class ProductVariantSerializer(serializers.ModelSerializer):
    available = serializers.SerializerMethodField()

    class Meta:
        model = ProductVariant
        fields = (
            "sku",
            "manufacturer",
            "oem_code",
            "barcode",
            "quality_grade",
            "package_quantity",
            "package_unit",
            "warranty_months",
            "material",
            "karat",
            "purity",
            "size",
            "weight_grams",
            "price_rial",
            "compare_at_price_rial",
            "available",
        )

    def get_available(self, obj: ProductVariant) -> int:
        try:
            return obj.inventory.available
        except ObjectDoesNotExist:
            return 0


class VehicleTrimSerializer(serializers.ModelSerializer):
    class Meta:
        model = VehicleTrim
        fields = ("id", "name", "engine_code", "year_from", "year_to")


class VehicleModelSerializer(serializers.ModelSerializer):
    trims = VehicleTrimSerializer(many=True, read_only=True)

    class Meta:
        model = VehicleModel
        fields = ("id", "name", "slug", "trims")


class VehicleMakeSerializer(serializers.ModelSerializer):
    models = VehicleModelSerializer(many=True, read_only=True)

    class Meta:
        model = VehicleMake
        fields = ("id", "name", "slug", "models")


class ProductFitmentSerializer(serializers.ModelSerializer):
    make = serializers.CharField(source="vehicle_model.make.name", read_only=True)
    model = serializers.CharField(source="vehicle_model.name", read_only=True)
    model_slug = serializers.CharField(source="vehicle_model.slug", read_only=True)
    trim_name = serializers.CharField(source="trim.name", read_only=True, default="")
    variant_sku = serializers.CharField(source="variant.sku", read_only=True, default="")

    class Meta:
        model = ProductFitment
        fields = ("make", "model", "model_slug", "trim_name", "variant_sku", "year_from", "year_to", "engine_code", "note", "is_verified")


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    collections = CollectionSerializer(
        many=True,
        read_only=True,
    )

    images = ProductImageSerializer(
        many=True,
        read_only=True,
    )

    variants = ProductVariantSerializer(
        many=True,
        read_only=True,
    )

    compatible_vehicles = ProductFitmentSerializer(
        source="fitments",
        many=True,
        read_only=True,
    )

    class Meta:
        model = Product
        fields = (
            "name",
            "slug",
            "category",
            "collections",
            "short_description",
            "description",
            "gender",
            "allow_custom_size",
            "is_featured",
            "images",
            "variants",
            "compatible_vehicles",
        )