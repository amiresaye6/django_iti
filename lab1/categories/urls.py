from django.urls import path
from categories.views import categories_landing, category_show, create_category, edit_category, delete_category

urlpatterns = [
    path('landing', categories_landing, name='categoriesLanding'),
    path('<int:category_id>', category_show, name='categoryShow'),
    path('create', create_category, name='createCategory'),
    path('edit/<int:category_id>', edit_category, name='editCategory'),
    path('delete/<int:category_id>', delete_category, name='deleteCategory'),
]