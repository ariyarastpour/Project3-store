import pytest
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

from accounts.api.v1.serializers import (
    RegistrationSerializer,
    ActivationSerializer,
    ActivationCodeSerializer,
    CustomTokenObtainPairSerializer,
    PasswordResetConfirmSerializer,
)
from accounts.models import ActivationToken, PasswordResetToken

User = get_user_model()


# ─── RegistrationSerializer ───

@pytest.mark.django_db
def test_registration_duplicate_email(create_user):
    data = {
        "email": "test@gmail.com",  # همان ایمیل fixture
        "password": "StrongPass123!",
        "confirm_password": "StrongPass123!",
    }
    serializer = RegistrationSerializer(data=data)
    assert not serializer.is_valid()
    assert "email" in serializer.errors


@pytest.mark.django_db
def test_registration_password_mismatch():
    data = {
        "email": "new@gmail.com",
        "password": "StrongPass123!",
        "confirm_password": "Different123!",
    }
    serializer = RegistrationSerializer(data=data)
    assert not serializer.is_valid()
    assert "confirm_password" in serializer.errors


@pytest.mark.django_db
def test_registration_email_lowercased():
    data = {
        "email": "New@Gmail.Com",
        "password": "StrongPass123!",
        "confirm_password": "StrongPass123!",
    }
    serializer = RegistrationSerializer(data=data)
    assert serializer.is_valid(), serializer.errors
    assert serializer.validated_data["email"] == "new@gmail.com"


@pytest.mark.django_db
def test_registration_creates_inactive_unverified_user():
    data = {
        "email": "new@gmail.com",
        "password": "StrongPass123!",
        "confirm_password": "StrongPass123!",
    }
    serializer = RegistrationSerializer(data=data)
    assert serializer.is_valid(), serializer.errors
    user = serializer.save()
    assert user.is_active is False
    assert user.is_verified is False


# ─── ActivationSerializer ───

@pytest.mark.django_db
def test_activation_invalid_token():
    serializer = ActivationSerializer(
        data={"token": "00000000-0000-0000-0000-000000000000"}
    )
    assert not serializer.is_valid()


@pytest.mark.django_db
def test_activation_expired_token(unverified_user):
    token_obj = ActivationToken.objects.create(
        user=unverified_user,
        expires_at=timezone.now() - timedelta(hours=1),
    )
    serializer = ActivationSerializer(data={"token": str(token_obj.token)})
    assert not serializer.is_valid()


@pytest.mark.django_db
def test_activation_already_verified_user(create_user):
    # create_user ایز verified است
    token_obj = ActivationToken.objects.create(user=create_user)
    serializer = ActivationSerializer(data={"token": str(token_obj.token)})
    assert not serializer.is_valid()


# ─── ActivationCodeSerializer ───

@pytest.mark.django_db
def test_activation_code_wrong_code(unverified_user):
    ActivationToken.objects.create(user=unverified_user, otp_code="123456")
    serializer = ActivationCodeSerializer(
        data={"email": unverified_user.email, "code": "000000"}
    )
    assert not serializer.is_valid()


@pytest.mark.django_db
def test_activation_code_valid(unverified_user):
    ActivationToken.objects.create(user=unverified_user, otp_code="123456")
    serializer = ActivationCodeSerializer(
        data={"email": unverified_user.email, "code": "123456"}
    )
    assert serializer.is_valid(), serializer.errors
    assert serializer.validated_data["token_obj"].otp_code == "123456"


# ─── CustomTokenObtainPairSerializer ───

@pytest.mark.django_db
def test_jwt_denied_for_unverified_user(unverified_user):
    serializer = CustomTokenObtainPairSerializer(
        data={"email": unverified_user.email, "password": "StrongPass123!"}
    )
    assert not serializer.is_valid()


@pytest.mark.django_db
def test_jwt_contains_user_type(create_user):
    serializer = CustomTokenObtainPairSerializer(
        data={"email": create_user.email, "password": "StrongPass123!"}
    )
    assert serializer.is_valid(), serializer.errors
    assert serializer.validated_data["user_type"] == create_user.user_type


# ─── PasswordResetConfirmSerializer ───

@pytest.mark.django_db
def test_password_reset_requires_token_or_code():
    serializer = PasswordResetConfirmSerializer(
        data={
            "new_password": "NewPass123!",
            "confirm_password": "NewPass123!",
        }
    )
    assert not serializer.is_valid()


@pytest.mark.django_db
def test_password_reset_password_mismatch(create_user):
    token_obj = PasswordResetToken.objects.create(user=create_user)
    serializer = PasswordResetConfirmSerializer(
        data={
            "token": str(token_obj.token),
            "new_password": "NewPass123!",
            "confirm_password": "Different123!",
        }
    )
    assert not serializer.is_valid()


@pytest.mark.django_db
def test_password_reset_expired_token(create_user):
    token_obj = PasswordResetToken.objects.create(
        user=create_user,
        expires_at=timezone.now() - timedelta(minutes=1),
    )
    serializer = PasswordResetConfirmSerializer(
        data={
            "token": str(token_obj.token),
            "new_password": "NewPass123!",
            "confirm_password": "NewPass123!",
        }
    )
    assert not serializer.is_valid()