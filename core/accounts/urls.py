from django.urls import path, include
from . import views
from .forms import SetPasswordForm
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("api/v1/", include("accounts.api.v1.urls")),
    path("signup/", views.SignUpView.as_view(), name="sign-up"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path(
        "password_reset/",
        auth_views.PasswordResetView.as_view(
            template_name="accounts/reset_password/reset_password.html"
        ),
        name="password_reset",
    ),
    path(
        "password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="accounts/reset_password/reset_password_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="accounts/reset_password/reset_password_form.html",
            form_class=SetPasswordForm,
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="accounts/reset_password/reset_password_complete.html"
        ),
        name="password_reset_complete",
    ),
    # Verification
    path(
        "send-verification/",
        views.SendVerificationView.as_view(),
        name="send-verification",
    ),
    path("verify-code/", views.VerifyCodePageView.as_view(), name="verify-code"),
    path("verify-email/", views.VerifyEmailView.as_view(), name="verify-email"),
]
