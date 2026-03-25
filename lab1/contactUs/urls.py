from django.urls import path
from contactUs.views import contactUs

urlpatterns = [
    path('', contactUs, name='contactUs')
]