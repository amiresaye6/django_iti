from django.db import models
from django.shortcuts import reverse
from categories.models import Category

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    image = models.ImageField(upload_to='products/images', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        related_name='products'
    )

    def __str__(self):
        return f'{self.name}'

    @property
    def image_url(self):
        return f'/media/{self.image}' if self.image else None

    @property
    def show_url(self):
        return reverse("products.show", args=[self.id])

    @property
    def edit_url(self):
        return reverse("products.edit", args=[self.id])

    @property
    def delete_url(self):
        return reverse("products.delete", args=[self.id])