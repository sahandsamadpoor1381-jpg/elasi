from django.core.exceptions import ValidationError
from django.db import models


class VehicleMake(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ("sort_order", "name")
        verbose_name = "Vehicle make"
        verbose_name_plural = "Vehicle makes"

    def __str__(self):
        return self.name


class VehicleModel(models.Model):
    make = models.ForeignKey(VehicleMake, on_delete=models.PROTECT, related_name="models")
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("make__sort_order", "name")
        constraints = [models.UniqueConstraint(fields=("make", "slug"), name="unique_vehicle_model_per_make")]
        verbose_name = "Vehicle model"
        verbose_name_plural = "Vehicle models"

    def __str__(self):
        return f"{self.make.name} {self.name}"


class VehicleTrim(models.Model):
    model = models.ForeignKey(VehicleModel, on_delete=models.CASCADE, related_name="trims")
    name = models.CharField(max_length=100)
    engine_code = models.CharField(max_length=40, blank=True)
    year_from = models.PositiveSmallIntegerField(null=True, blank=True)
    year_to = models.PositiveSmallIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("name", "engine_code")
        constraints = [models.UniqueConstraint(fields=("model", "name", "engine_code"), name="unique_vehicle_trim_per_model")]
        verbose_name = "Vehicle trim"
        verbose_name_plural = "Vehicle trims"

    def __str__(self):
        return f"{self.model} — {self.name}" + (f" ({self.engine_code})" if self.engine_code else "")


class Category(models.Model):
    name = models.CharField(
        max_length=120,
        unique=True,
    )

    slug = models.SlugField(
        max_length=140,
        unique=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    sort_order = models.PositiveIntegerField(
        default=0,
    )

    class Meta:
        ordering = ("sort_order", "name")
        verbose_name_plural = "Categories"

    def __str__(self) -> str:
        return self.name


class Collection(models.Model):
    name = models.CharField(
        max_length=120,
        unique=True,
    )

    slug = models.SlugField(
        max_length=140,
        unique=True,
    )

    description = models.TextField(
        blank=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    class Gender(models.TextChoices):
        WOMEN = "women", "Women"
        MEN = "men", "Men"
        UNISEX = "unisex", "Unisex"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "Active"
        ARCHIVED = "archived", "Archived"

    name = models.CharField(
        max_length=180,
    )

    slug = models.SlugField(
        max_length=200,
        unique=True,
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
    )

    collections = models.ManyToManyField(
        Collection,
        related_name="products",
        blank=True,
    )

    short_description = models.CharField(
        max_length=300,
        blank=True,
    )

    description = models.TextField(
        blank=True,
    )

    gender = models.CharField(
        max_length=10,
        choices=Gender.choices,
        default=Gender.UNISEX,
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT,
    )

    allow_custom_size = models.BooleanField(
        default=False,
    )

    is_featured = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def __str__(self) -> str:
        return self.name


class ProductFitment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="fitments")
    variant = models.ForeignKey("ProductVariant", on_delete=models.CASCADE, null=True, blank=True, related_name="fitments")
    vehicle_model = models.ForeignKey(VehicleModel, on_delete=models.PROTECT, related_name="product_fitments")
    trim = models.ForeignKey(VehicleTrim, on_delete=models.SET_NULL, null=True, blank=True, related_name="product_fitments")
    year_from = models.PositiveSmallIntegerField(null=True, blank=True)
    year_to = models.PositiveSmallIntegerField(null=True, blank=True)
    engine_code = models.CharField(max_length=40, blank=True)
    note = models.CharField(max_length=240, blank=True)
    is_verified = models.BooleanField(default=False)

    class Meta:
        ordering = ("vehicle_model__make__sort_order", "vehicle_model__name", "year_from")
        constraints = [
            models.UniqueConstraint(
                fields=("product", "variant", "vehicle_model", "trim", "year_from", "year_to", "engine_code"),
                name="unique_product_vehicle_fitment",
            ),
            models.CheckConstraint(
                condition=models.Q(year_to__isnull=True) | models.Q(year_from__isnull=True) | models.Q(year_to__gte=models.F("year_from")),
                name="fitment_year_range_valid",
            ),
        ]
        verbose_name = "Product vehicle fitment"
        verbose_name_plural = "Product vehicle fitments"

    def clean(self):
        if self.variant_id and self.product_id and self.variant.product_id != self.product_id:
            raise ValidationError({"variant": "Selected variant must belong to this product."})

    def __str__(self):
        sku = f" ({self.variant.sku})" if self.variant_id else ""
        return f"{self.product.name}{sku} — {self.vehicle_model}"


class ProductVariant(models.Model):
    class Material(models.TextChoices):
        STANDARD = "standard", "Standard part"
        GOLD = "gold", "Gold (legacy)"
        SILVER = "silver", "Silver (legacy)"
        OTHER = "other", "Other"

    class QualityGrade(models.TextChoices):
        OEM = "oem", "OEM"
        ORIGINAL = "original", "Original"
        AFTERMARKET = "aftermarket", "Aftermarket"
        USED = "used", "Used"
        UNSPECIFIED = "unspecified", "Unspecified"

    class PackageUnit(models.TextChoices):
        PIECE = "piece", "Piece"
        PAIR = "pair", "Pair"
        SET = "set", "Set"
        LITER = "liter", "Liter"
        KIT = "kit", "Kit"

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="variants",
    )

    sku = models.CharField(
        max_length=80,
        unique=True,
    )

    manufacturer = models.CharField(max_length=120, blank=True)
    oem_code = models.CharField(max_length=80, blank=True, db_index=True)
    barcode = models.CharField(max_length=80, blank=True)
    quality_grade = models.CharField(max_length=16, choices=QualityGrade.choices, default=QualityGrade.UNSPECIFIED)
    package_quantity = models.PositiveIntegerField(default=1)
    package_unit = models.CharField(max_length=12, choices=PackageUnit.choices, default=PackageUnit.PIECE)
    warranty_months = models.PositiveSmallIntegerField(default=0)

    material = models.CharField(
        max_length=10,
        choices=Material.choices,
        default=Material.STANDARD,
        blank=True,
    )

    karat = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
    )

    purity = models.CharField(
        max_length=20,
        blank=True,
    )

    size = models.CharField(
        max_length=50,
        blank=True,
    )

    weight_grams = models.DecimalField(
        max_digits=8,
        decimal_places=3,
        null=True,
        blank=True,
    )

    price_rial = models.PositiveBigIntegerField()

    compare_at_price_rial = models.PositiveBigIntegerField(
        null=True,
        blank=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def __str__(self) -> str:
        return f"{self.product.name} - {self.sku}"


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images",
    )

    image = models.ImageField(
        upload_to="products/%Y/%m/",
    )

    alt_text = models.CharField(
        max_length=180,
        blank=True,
    )

    sort_order = models.PositiveIntegerField(
        default=0,
    )

    is_primary = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ("sort_order", "id")
        constraints = [
            models.UniqueConstraint(
                fields=("product",),
                condition=models.Q(is_primary=True),
                name="unique_primary_image_per_product",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.product.name} image"