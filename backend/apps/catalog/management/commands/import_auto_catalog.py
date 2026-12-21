import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.inventory.models import InventoryBalance
from apps.catalog.models import Category, Product, ProductFitment, ProductVariant, VehicleMake, VehicleModel, VehicleTrim


REQUIRED_COLUMNS = {"category_name", "category_slug", "product_name", "product_slug", "sku", "price_toman"}
DIGIT_MAP = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


def clean(value):
    return (value or "").strip()


def parse_integer(value, field, *, default=None):
    value = clean(value).translate(DIGIT_MAP).replace(",", "").replace("٬", "")
    if not value:
        return default
    try:
        return int(value)
    except ValueError as error:
        raise ValueError(f"{field} must be an integer") from error


class Command(BaseCommand):
    help = "Import/upsert an automotive product and fitment CSV. Prices are Toman; inventory is absolute on-hand stock."

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=Path)
        parser.add_argument("--dry-run", action="store_true", help="Validate and preview changes, then roll back all database writes.")

    def handle(self, *args, **options):
        path = options["csv_file"]
        if not path.is_file():
            raise CommandError(f"CSV file not found: {path}")
        try:
            stream = path.open("r", encoding="utf-8-sig", newline="")
        except OSError as error:
            raise CommandError(f"Could not open CSV: {error}") from error

        with stream:
            reader = csv.DictReader(stream)
            missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
            if missing:
                raise CommandError("Missing required columns: " + ", ".join(sorted(missing)))
            rows = list(reader)

        created = updated = failed = 0
        row_errors = []
        with transaction.atomic():
            for row_number, row in enumerate(rows, start=2):
                try:
                    with transaction.atomic():
                        was_created = self.import_row(row)
                    created += int(was_created)
                    updated += int(not was_created)
                except Exception as error:  # isolate malformed rows; valid rows can still import
                    failed += 1
                    row_errors.append(f"Row {row_number}: {error}")
            if options["dry_run"]:
                transaction.set_rollback(True)

        mode = "Validated (rolled back)" if options["dry_run"] else "Imported"
        self.stdout.write(self.style.SUCCESS(f"{mode}: {created} new SKU(s), {updated} updated SKU row(s), {failed} failed row(s)."))
        for message in row_errors:
            self.stderr.write(self.style.ERROR(message))
        if failed:
            raise CommandError(f"{failed} row(s) need correction; see errors above.")

    def import_row(self, row):
        category_name = clean(row.get("category_name"))
        category_slug = clean(row.get("category_slug"))
        name = clean(row.get("product_name"))
        slug = clean(row.get("product_slug"))
        sku = clean(row.get("sku"))
        if not all((category_name, category_slug, name, slug, sku)):
            raise ValueError("category, product name/slug and SKU cannot be empty")

        category, _ = Category.objects.get_or_create(slug=category_slug, defaults={"name": category_name})
        if category.name != category_name:
            raise ValueError(f"category slug '{category_slug}' already belongs to '{category.name}'")
        product, _ = Product.objects.update_or_create(
            slug=slug,
            defaults={
                "name": name,
                "category": category,
                "short_description": clean(row.get("short_description")),
                "description": clean(row.get("description")),
                "status": Product.Status.ACTIVE if clean(row.get("status", "active")).lower() == "active" else Product.Status.DRAFT,
                "is_featured": clean(row.get("is_featured")).lower() in {"1", "true", "yes", "بله"},
            },
        )
        price_toman = parse_integer(row.get("price_toman"), "price_toman")
        if price_toman is None or price_toman <= 0:
            raise ValueError("price_toman must be greater than zero")
        compare_toman = parse_integer(row.get("compare_at_toman"), "compare_at_toman", default=None)
        stock = parse_integer(row.get("stock"), "stock", default=None)
        variant, variant_created = ProductVariant.objects.update_or_create(
            sku=sku,
            defaults={
                "product": product,
                "manufacturer": clean(row.get("manufacturer")),
                "oem_code": clean(row.get("oem_code")),
                "barcode": clean(row.get("barcode")),
                "quality_grade": clean(row.get("quality_grade")) or ProductVariant.QualityGrade.UNSPECIFIED,
                "package_quantity": parse_integer(row.get("package_quantity"), "package_quantity", default=1),
                "package_unit": clean(row.get("package_unit")) or ProductVariant.PackageUnit.PIECE,
                "warranty_months": parse_integer(row.get("warranty_months"), "warranty_months", default=0),
                "material": ProductVariant.Material.STANDARD,
                "price_rial": price_toman * 10,
                "compare_at_price_rial": compare_toman * 10 if compare_toman else None,
                "is_active": clean(row.get("status", "active")).lower() == "active",
            },
        )
        if stock is not None:
            if stock < 0:
                raise ValueError("stock cannot be negative")
            balance, _ = InventoryBalance.objects.get_or_create(variant=variant)
            if stock < balance.reserved:
                raise ValueError(f"stock {stock} is below the already-reserved quantity {balance.reserved}")
            balance.on_hand = stock
            balance.save(update_fields=("on_hand", "updated_at"))

        make_slug = clean(row.get("vehicle_make_slug"))
        model_slug = clean(row.get("vehicle_model_slug"))
        if make_slug or model_slug:
            if not (make_slug and model_slug):
                raise ValueError("vehicle_make_slug and vehicle_model_slug must be provided together")
            try:
                vehicle_model = VehicleModel.objects.select_related("make").get(make__slug=make_slug, slug=model_slug, is_active=True)
            except VehicleModel.DoesNotExist as error:
                raise ValueError(f"unknown active vehicle fitment: {make_slug}/{model_slug}") from error
            trim_name = clean(row.get("trim_name"))
            trim = None
            if trim_name:
                try:
                    trim = VehicleTrim.objects.get(model=vehicle_model, name=trim_name, is_active=True)
                except VehicleTrim.DoesNotExist as error:
                    raise ValueError(f"unknown trim '{trim_name}' for {vehicle_model}") from error
            year_from = parse_integer(row.get("year_from"), "year_from", default=None)
            year_to = parse_integer(row.get("year_to"), "year_to", default=None)
            ProductFitment.objects.update_or_create(
                product=product,
                variant=variant,
                vehicle_model=vehicle_model,
                trim=trim,
                year_from=year_from,
                year_to=year_to,
                engine_code=clean(row.get("engine_code")),
                defaults={"note": clean(row.get("fitment_note")), "is_verified": clean(row.get("fitment_verified")).lower() in {"1", "true", "yes", "بله"}},
            )
        return variant_created
