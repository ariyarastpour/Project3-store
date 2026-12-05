from django.urls import path
from .. import views

urlpatterns = [
    path("", views.OrderView.as_view(), name="order-list"),
    path(
        "<int:pk>/",
        views.OrderDetailView.as_view(),
        name="order-detail",
    ),
    path(
        "<int:pk>/invoice/",
        views.OrderInvoiceView.as_view(),
        name="order-invoice",
    ),
]
