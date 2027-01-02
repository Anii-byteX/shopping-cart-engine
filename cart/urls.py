from django.urls import path
from . import views

urlpatterns = [
    path("", views.ProductList.as_view()),
    path("products/", views.ProductList.as_view()),
    path("cart/", views.CartView.as_view()),
    path("cart/items/", views.AddItem.as_view()),
    path("cart/items/<int:pk>/", views.ItemDetail.as_view()),
]
