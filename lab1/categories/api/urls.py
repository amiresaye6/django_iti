from django.urls import path
from categories.api.views import category_list, category_detail

urlpatterns = [
    path('', category_list, name='api_categories_list'),
    path('<int:pk>/', category_detail, name='api_category_detail'),
]