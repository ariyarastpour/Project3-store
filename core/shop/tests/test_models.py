import pytest
from shop.models import Product


def test_offer_with_discount():
    p = Product(price=100, discount_percent=20)
    assert p.offer() == 80.0


def test_offer_without_discount():
    p = Product(price=100, discount_percent=0)
    assert p.offer() == 100


def test_offer_with_100_percent_discount():
    p = Product(price=100, discount_percent=100)
    assert p.offer() == 0.0


def test_offer_with_odd_discount():
    p = Product(price=999, discount_percent=33)
    assert p.offer() == pytest.approx(999 - 999 * 33 / 100)


@pytest.mark.django_db
def test_product_is_published(product):
    assert product.is_published() is False 
    product.status = True
    assert product.is_published() is True


@pytest.mark.django_db
def test_product_ordering_by_created_date(product):
    # Meta.ordering = ["-created_date"]
    products = list(Product.objects.all())
    assert products[0] == product