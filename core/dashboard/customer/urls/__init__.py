from django.urls import path, include

app_name = "customer"

urlpatterns = [
    path("profile/", include("dashboard.customer.urls.profile")),
    path("address/", include("dashboard.customer.urls.address")),
    path("order/", include("dashboard.customer.urls.order")),
    path("wishlist/", include("dashboard.customer.urls.wishlist")),
]
