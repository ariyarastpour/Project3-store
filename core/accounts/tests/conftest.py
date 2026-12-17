import pytest
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.fixture
def create_user(db):
    """کاربر تایید شده و فعال — برای تست‌هایی که نیاز به کاربر کامل دارند"""
    return User.objects.create_user(
        email="test@gmail.com",
        password="StrongPass123!",
        is_verified=True,
        is_active=True,
    )


@pytest.fixture
def unverified_user(db):
    """کاربر تاییدنشده — برای تست مرزهای امنیتی"""
    return User.objects.create_user(
        email="unverified@gmail.com",
        password="StrongPass123!",
        is_verified=False,
        is_active=False,
    )