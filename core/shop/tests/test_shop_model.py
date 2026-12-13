from django.test import TestCase
from django.utils import timezone
from datetime import datetime

from accounts.models import User, Profile
from ..models import Product, Category


class TestShopModel(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="test@test.com",
            password="test_password//",
        )
        self.profile = self.user.profile
        self.profile.first_name = "t_first_name"
        self.profile.last_name = "t_last_name"
        self.profile.phone_number = "09901102700"
        self.profile.description = "test_description"
        self.profile.save()

        self.category = Category.objects.create(
            title="test_category",
            slug="test-category",
        )

    def test_create_product_with_valid_data(self):
        product = Product.objects.create(
            user=self.profile,               
            title="test_title",
            slug="test-title",             
            image="img/products/test.jpg",
            description="test_description",
            category=self.category,        
            stock=10,
            status=True,
            price="999990",
            discount_percent="10",
            published_date=timezone.now(),
        )
        self.assertTrue(Product.objects.filter(slug=product.slug).exists())