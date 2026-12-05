from django.urls import path
from .. import views

urlpatterns = [
    path("", views.WishListView.as_view(), name="wishlist"),
    path(
        "delete/<int:pk>/",
        views.DeleteWishView.as_view(),
        name="delete-wish",
    ),
]
