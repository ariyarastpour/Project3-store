import pytest
from django.contrib.auth import get_user_model
from shop.models import Category, Product
from accounts.models import Profile

User = get_user_model()


@pytest.fixture
def category(db):
    return Category.objects.create(
        title="Test Category",
        slug="test-category",
    )


@pytest.fixture
def product(db, category):
    user = User.objects.create_user(
        email="seller@gmail.com",
        password="StrongPass123!",
    )
    profile = Profile.objects.get(user=user)
    return Product.objects.create(
        user=profile,
        title="Test Product",
        slug="test-product",
        description="desc",
        category=category,
        price=1000,
        discount_percent=20,
        published_date="2025-01-01T00:00:00Z",
    )