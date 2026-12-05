from rest_framework import permissions
from accounts.models import UserType


class IsAdminUserType(permissions.BasePermission):
    """
    فقط کاربرانی که user_type آنها admin یا superuser است اجازه دسترسی دارند.
    """

    message = "شما دسترسی به این بخش را ندارید."

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type in [
            UserType.admin,
            UserType.superuser,
        ]


class IsCustomerUserType(permissions.BasePermission):
    """
    فقط کاربرانی که user_type آنها customer است اجازه دسترسی دارند.
    """

    message = "این بخش مخصوص مشتریان است."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.user_type == UserType.customer
        )


class IsSuperUserType(permissions.BasePermission):
    """
    فقط سوپر یوزرها (مدیر کل) اجازه دسترسی دارند.
    """

    message = "این بخش فقط برای مدیر کل است."

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.user_type == UserType.superuser
        )
