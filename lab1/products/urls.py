from django.urls import path
from products.views import products_list, product_detail, create_product, edit_product, delete_product

urlpatterns = [
    path('', products_list, name='productsList'),
    path('<int:product_id>', product_detail, name='productDetails'),
    path('create', create_product, name='createProduct'),
    path('edit/<int:product_id>', edit_product, name='editProduct'),
    path('delete/<int:product_id>', delete_product, name='deleteProduct'),
]