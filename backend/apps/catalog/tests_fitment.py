from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Product, ProductFitment, ProductVariant, VehicleMake, VehicleModel, VehicleTrim


class VehicleFitmentAPITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.make, _ = VehicleMake.objects.get_or_create(slug="peugeot", defaults={"name": "پژو"})
        cls.model, _ = VehicleModel.objects.get_or_create(make=cls.make, slug="206", defaults={"name": "۲۰۶"})
        cls.trim, _ = VehicleTrim.objects.get_or_create(model=cls.model, name="تیپ ۲", engine_code="TU3")
        category = Category.objects.create(name="ترمز", slug="brakes")
        cls.product = Product.objects.create(name="لنت ترمز جلو", slug="front-brake-pads", category=category, status=Product.Status.ACTIVE)
        cls.variant = ProductVariant.objects.create(product=cls.product, sku="PAD-206-OEM-1", manufacturer="ایساکو", oem_code="OEM206001", quality_grade=ProductVariant.QualityGrade.OEM, package_quantity=4, package_unit=ProductVariant.PackageUnit.PIECE, warranty_months=6, price_rial=4500000)
        ProductFitment.objects.create(product=cls.product, variant=cls.variant, vehicle_model=cls.model, trim=cls.trim, year_from=1390, year_to=1400, engine_code="TU3", is_verified=True)

    def test_public_vehicle_tree_includes_models_and_trims(self):
        response = self.client.get("/api/v1/vehicles/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        peugeot = next(item for item in response.data if item["slug"] == "peugeot")
        model = next(item for item in peugeot["models"] if item["slug"] == "206")
        self.assertIn("TU3", [trim["engine_code"] for trim in model["trims"]])

    def test_product_filter_by_vehicle_and_year(self):
        response = self.client.get("/api/v1/products/", {"make": "peugeot", "model": "206", "trim": "تیپ ۲", "year": "1395"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([item["slug"] for item in response.data], ["front-brake-pads"])
        self.assertEqual(response.data[0]["compatible_vehicles"][0]["is_verified"], True)
        self.assertEqual(response.data[0]["compatible_vehicles"][0]["variant_sku"], "PAD-206-OEM-1")
        self.assertEqual(response.data[0]["variants"][0]["oem_code"], "OEM206001")
        self.assertEqual(response.data[0]["variants"][0]["package_quantity"], 4)

    def test_search_supports_oem_code_and_manufacturer(self):
        response = self.client.get("/api/v1/products/", {"q": "OEM206001"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["slug"], "front-brake-pads")
        manufacturer_response = self.client.get("/api/v1/products/", {"manufacturer": "ایساکو"})
        self.assertEqual([item["slug"] for item in manufacturer_response.data], ["front-brake-pads"])

    def test_out_of_range_year_hides_product(self):
        response = self.client.get("/api/v1/products/?model=206&year=1402")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])
