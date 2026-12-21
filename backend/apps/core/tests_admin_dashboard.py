from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase


class AdminDashboardPermissionTests(APITestCase):
    url = "/api/v1/admin/dashboard/"

    def test_anonymous_and_non_staff_cannot_access_dashboard(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        user = get_user_model().objects.create_user(username="shopper", password="pass", is_staff=False)
        self.client.force_authenticate(user=user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_staff_user_gets_dashboard_metrics(self):
        user = get_user_model().objects.create_user(username="manager", password="pass", is_staff=True)
        self.client.force_authenticate(user=user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("metrics", response.data)
        self.assertIn("orders", response.data)
        self.assertIn("low_stock", response.data)
        self.assertIn("wholesale_applications", response.data)
