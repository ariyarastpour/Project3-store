from django.test import TestCase, Client
from django.urls import reverse

class TestShopView(TestCase):

    def setUp(self):
        self.client = Client()

    def test_shop_list_url_successfull_response(self):
        url = reverse("shop:list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(str(response.content).find("list"))