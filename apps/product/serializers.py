from rest_framework import serializers

from apps.product.models import Category, Models, Product, ProductImage

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image']

class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = "__all__"

class ModelsSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)

    class Meta:
        model = Models
        fields = "__all__"

class CategorySerializer(serializers.ModelSerializer):
    models = ModelsSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = "__all__"

