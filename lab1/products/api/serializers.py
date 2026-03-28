from rest_framework import serializers
from products.models import Product
from categories.api.serializers import CategoryModelSerializer

class ProductModelSerializer(serializers.ModelSerializer):
    category = CategoryModelSerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True, required=False)
    
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')