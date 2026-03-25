from django.urls import path
from products.views import products_list, product_detail


urlpatterns = [
    path('', products_list, name='productsList'),
    path('<int:product_id>', product_detail, name='productDetails'),
]