from django.contrib import admin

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


class VehicleTrimInline(admin.TabularInline):
    model = VehicleTrim
    extra = 0


@admin.register(VehicleMake)
class VehicleMakeAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "sort_order")
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(VehicleModel)
class VehicleModelAdmin(admin.ModelAdmin):
    list_display = ("name", "make", "slug", "is_active")
    list_filter = ("make", "is_active")
    search_fields = ("name", "slug", "make__name")
    autocomplete_fields = ("make",)
    inlines = (VehicleTrimInline,)


@admin.register(VehicleTrim)
class VehicleTrimAdmin(admin.ModelAdmin):
    list_display = ("name", "model", "engine_code", "year_from", "year_to", "is_active")
    list_filter = ("model__make", "is_active")
    search_fields = ("name", "engine_code", "model__name", "model__make__name")
    autocomplete_fields = ("model",)


class ProductFitmentInline(admin.TabularInline):
    model = ProductFitment
    extra = 0
    autocomplete_fields = ("vehicle_model", "trim", "variant")
    fields = ("vehicle_model", "variant", "trim", "year_from", "year_to", "engine_code", "note", "is_verified")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "is_active",
        "sort_order",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "slug",
    )

    prepopulated_fields = {
        "slug": ("name",),
    }


@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "slug",
    )

    prepopulated_fields = {
        "slug": ("name",),
    }


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 0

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
        "is_active",
    )


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 0

    fields = (
        "image",
        "alt_text",
        "sort_order",
        "is_primary",
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "gender",
        "status",
        "is_featured",
        "allow_custom_size",
        "updated_at",
    )

    list_filter = (
        "status",
        "gender",
        "category",
        "is_featured",
        "allow_custom_size",
    )

    search_fields = (
        "name",
        "slug",
        "short_description",
    )

    prepopulated_fields = {
        "slug": ("name",),
    }

    filter_horizontal = (
        "collections",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = (
        ProductVariantInline,
        ProductImageInline,
        ProductFitmentInline,
    )


@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = (
        "sku",
        "product",
        "manufacturer",
        "oem_code",
        "quality_grade",
        "package_quantity",
        "material",
        "karat",
        "size",
        "price_rial",
        "is_active",
    )

    list_filter = (
        "quality_grade",
        "package_unit",
        "material",
        "is_active",
    )

    search_fields = (
        "sku",
        "oem_code",
        "barcode",
        "manufacturer",
        "product__name",
        "product__slug",
    )

    autocomplete_fields = (
        "product",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = (
        "product",
        "image",
        "sort_order",
        "is_primary",
        "created_at",
    )

    list_filter = (
        "is_primary",
    )

    search_fields = (
        "product__name",
        "product__slug",
        "alt_text",
    )

    autocomplete_fields = (
        "product",
    )

    readonly_fields = (
        "created_at",
    )