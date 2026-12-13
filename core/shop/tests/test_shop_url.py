from django.test import SimpleTestCase
from django.urls import resolve, reverse
from .. import views

class TestShopUrl(SimpleTestCase):

    def test_shop_list_url_resolve(self):
        url = reverse("shop:list")
        self.assertEqual(resolve(url).func.view_class, views.ListViewModel)

    def test_shop_grid_url_resolve(self):
        url = reverse("shop:list_grid")
        self.assertEqual(resolve(url).func.view_class, views.GridView)

    def test_shop_detail_url_resolve(self):
        url = reverse("shop:detail", kwargs={"slug":"test_slug"})
        self.assertEqual(resolve(url).func.view_class, views.DetailViewModel)