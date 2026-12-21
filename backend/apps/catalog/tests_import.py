import csv
from tempfile import NamedTemporaryFile
from io import StringIO

from django.core.management import call_command, CommandError
from django.test import TestCase

from apps.inventory.models import InventoryBalance
from .models import Category, Product, ProductVariant, VehicleMake, VehicleModel


class AutomotiveCatalogImportTests(TestCase):
    def setUp(self):
        make = VehicleMake.objects.create(name="خودروی آزمون", slug="test-peugeot")
        VehicleModel.objects.create(make=make, name="۲۰۶", slug="test-206")
        self.row = {
            "category_name": "ترمز", "category_slug": "test-brakes",
            "product_name": "لنت جلو نمونه", "product_slug": "sample-front-pad",
            "short_description": "نمونه تست", "description": "",
            "sku": "TEST-PAD-206", "manufacturer": "ایساکو",
            "oem_code": "TEST-OEM-206", "barcode": "1234567890123",
            "quality_grade": "oem", "package_quantity": "4",
            "package_unit": "set", "warranty_months": "6",
            "price_toman": "۱٬۲۵۰٬۰۰۰", "compare_at_toman": "1,400,000",
            "stock": "7", "status": "active", "is_featured": "yes",
            "vehicle_make_slug": "test-peugeot", "vehicle_model_slug": "test-206",
            "trim_name": "", "year_from": "1390", "year_to": "1400",
            "engine_code": "TU3", "fitment_note": "نمونه", "fitment_verified": "yes",
        }

    def write_csv(self):
        file = NamedTemporaryFile(mode="w", encoding="utf-8", newline="", suffix=".csv")
        writer = csv.DictWriter(file, fieldnames=self.row.keys())
        writer.writeheader()
        writer.writerow(self.row)
        file.flush()
        return file

    def test_import_converts_toman_and_creates_fitment_and_stock(self):
        file = self.write_csv()
        output = StringIO()
        call_command("import_auto_catalog", file.name, stdout=output)
        variant = ProductVariant.objects.get(sku="TEST-PAD-206")
        self.assertEqual(variant.price_rial, 12_500_000)
        self.assertEqual(variant.oem_code, "TEST-OEM-206")
        self.assertEqual(InventoryBalance.objects.get(variant=variant).on_hand, 7)
        self.assertTrue(variant.product.fitments.filter(is_verified=True).exists())
        file.close()

    def test_dry_run_rolls_back_all_rows(self):
        file = self.write_csv()
        call_command("import_auto_catalog", file.name, dry_run=True, stdout=StringIO())
        self.assertFalse(Product.objects.filter(slug="sample-front-pad").exists())
        self.assertFalse(Category.objects.filter(slug="test-brakes").exists())
        file.close()

    def test_unknown_vehicle_fitment_does_not_partially_import_product(self):
        self.row["vehicle_make_slug"] = "missing-make"
        file = self.write_csv()
        with self.assertRaises(CommandError):
            call_command("import_auto_catalog", file.name, stdout=StringIO(), stderr=StringIO())
        self.assertFalse(Product.objects.filter(slug="sample-front-pad").exists())
        file.close()
