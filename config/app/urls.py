from django.urls import path
from .views import index, product, about, contact, home

urlpatterns = [
    path('', index),
    path('product/', product),
    path('about/', about),
    path('contact/', contact),
    path('home/', home),
]