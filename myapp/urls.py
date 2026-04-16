from django.urls import path
from .views import *

urlpatterns = [
    path('products/', ProductAPI.as_view()),
    path('products/<str:pk>/', ProductDetail.as_view()),

    path('cart/create/', CreateCart.as_view()),
    path('cart/add/', AddToCart.as_view()),
    path('cart/<str:cart_id>/', ViewCart.as_view()),
    path('cart/remove/<str:item_id>/', RemoveFromCart.as_view()),

    path('checkout/', Checkout.as_view()),
]