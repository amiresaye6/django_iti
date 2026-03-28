from django.urls import path
from products.api.views import product_list, product_detail

urlpatterns = [
    path('', product_list, name='api_products_list'),
    path('<int:pk>/', product_detail, name='api_product_detail'),
]