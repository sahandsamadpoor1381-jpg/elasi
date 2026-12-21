from rest_framework.test import APITestCase

from .models import WholesaleApplication


class WholesaleApplicationAPITests(APITestCase):
    url = "/api/v1/wholesale/applications/"

    def test_application_is_saved_and_phone_digits_are_normalized(self):
        response = self.client.post(
            self.url,
            {
                "name": "فروشگاه نمونه",
                "mobile": "۰۹۱۲۳۴۵۶۷۸۹",
                "business_type": "parts_store",
                "city": "تهران",
                "monthly_volume": "under_50",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        application = WholesaleApplication.objects.get(pk=response.data["id"])
        self.assertEqual(application.mobile, "09123456789")
        self.assertEqual(application.status, WholesaleApplication.Status.NEW)

    def test_invalid_mobile_is_rejected(self):
        response = self.client.post(
            self.url,
            {
                "name": "فروشگاه نمونه",
                "mobile": "۱۲۳۴",
                "business_type": "parts_store",
                "city": "تهران",
                "monthly_volume": "under_50",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(WholesaleApplication.objects.count(), 0)
