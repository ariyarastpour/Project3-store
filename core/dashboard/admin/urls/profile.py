from django.urls import path
from dashboard.customer.views.profile import (
    ProfileView,
    ChangePassView,
    CustomerDashboard,
)

urlpatterns = [
    path("", CustomerDashboard.as_view(), name="dashboard"),
    path("edit/", ProfileView.as_view(), name="profile"),
    path("change-pass/", ChangePassView.as_view(), name="change-pass"),
]
