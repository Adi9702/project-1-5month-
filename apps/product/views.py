from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.product.models import Product
from apps.product.serializers import ProductSerializer, CategorySerializer, ModelsSerializer

class ProductListAPIView(APIView):
    def get(self, request):
        products = Product.objects.all().order_by("_created_at")
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class CategoryListAPIView(APIView):
    def get(self, request):
        categories = Category.objects.all().order_by("_created_at")
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class ModelsListAPIView(APIView):
    def get(self, request):
        models = Models.objects.all().order_by("_created_at")
        serializer = ModelsSerializer(models, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)