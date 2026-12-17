import pytest
from django.utils import timezone
from datetime import timedelta

from accounts.models import (
    ActivationToken,
    PasswordResetToken,
    generate_otp,
)


def test_generate_otp_is_6_digits():
    code = generate_otp()
    assert len(code) == 6
    assert code.isdigit()
    assert 0 <= int(code) <= 999999


@pytest.mark.django_db
def test_activation_token_default_expiry_24h(create_user):
    token = ActivationToken.objects.create(user=create_user)
    delta = token.expires_at - timezone.now()
    assert 23 * 3600 < delta.total_seconds() <= 24 * 3600 + 5
    assert not token.is_expired()


@pytest.mark.django_db
def test_activation_token_is_expired(create_user):
    token = ActivationToken.objects.create(
        user=create_user,
        expires_at=timezone.now() - timedelta(hours=1),
    )
    assert token.is_expired()


@pytest.mark.django_db
def test_password_reset_token_default_expiry_15min(create_user):
    token = PasswordResetToken.objects.create(user=create_user)
    delta = token.expires_at - timezone.now()
    assert 14 * 60 < delta.total_seconds() <= 15 * 60 + 5
    assert not token.is_expired()


@pytest.mark.django_db
def test_password_reset_token_is_expired(create_user):
    token = PasswordResetToken.objects.create(
        user=create_user,
        expires_at=timezone.now() - timedelta(minutes=1),
    )
    assert token.is_expired()