from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.product.models import Product, Category, Models
from apps.product.serializers import ProductSerializer, CategorySerializer, ModelsSerializer, ProductDetailSerializer

from django.core.cache import cache
from rest_framework.generics import CreateAPIView


class ProductCreateAPIView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductListAPIView(APIView):
    def get(self, request):
        cahe_key = "product_list"
        cached_data = cache.get(cahe_key)

        if cached_data:
            # print ("кэшированные данные")

            return Response(cached_data, status=status.HTTP_200_OK)
        
        # print ("данные из базы данных")

        products = (
            Product.objects
            .select_related('category', 'model')
            .prefetch_related('images')
            .order_by("_created_at")
        )
        serializer = ProductSerializer(products, many=True)
        cache.set(cahe_key, serializer.data, timeout=60 * 2)  # хранит данные на 2 минуты
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        # это метод для создания нового продукта
        serializer = ProductDetailSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            cache.delete("product_list")  
            # очищаем кэш после добавления нового продукта
            return Response(serializer.data, status=201)
        
        return Response(serializer.errors, status=400)
    
    def product_filter(request):
        product = request.GET.get('product_id')
        category = request.GET.get('category_id')
        min_price = request.GET.get('minimum_price')
        max_price = request.GET.get('maximum_price')
        # тут берет все продукты

        if product:
            request = request.filter(id=product)
        if category:
            request = request.filter(category__id=category)
        if min_price:
            request = request.filter(price__gte=min_price)
        if max_price:
            request = request.filter(price__lte=max_price)
        return request
    
    # это должен был быть поиском
    def queryset_filter(request, queryset):
        search = request.GET.get('search')
        queryset = queryset.filter(title__icontains=search)
        return queryset

# это будет сортировка 
    def sort_filter(request, queryset):
        sort_by = request.GET.get('sort_by')
    # тут мы проверяем по какому параметру сортировать
        if sort_by == 'price_asc':
            queryset = queryset.order_by('price')
        # по возрастанию цены
        elif sort_by == 'price_desc':
            queryset = queryset.order_by('-price')
        # по убыванию цены
        elif sort_by == 'created_at_asc':
            queryset =queryset.order_by('created_at')
        # по возрастанию даты создания
        elif sort_by == 'created_at_desc':
            queryset =queryset.order_by('-created_at')
        # по убыванию даты создания
        return queryset
    
    

    
class ProductDetailAPIView(APIView):
    def get(self, request, uuuid):
        try:
            product = Product.objects.select_related('category', "model").prefetch_related('images').get(uuid=uuuid)
        except Product.DoesNotExist:
            return Response({"error": "Not found"}, status=404)
        
        serializer = ProductDetailSerializer(product)
        return Response(serializer.data)


class CategoryListAPIView(APIView):
    def get(self, request):
        categories = Category.objects.prefetch_related('models__products__images').all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ModelsListAPIView(APIView):
    def get(self, request):
        models = Models.objects.prefetch_related('products__images').all()
        serializer = ModelsSerializer(models, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class ProductDetailAPIView(APIView):
    def get(self, request, uuuid):
        try:
            product = Product.objects.select_related('category', "model").prefetch_related('images').get(uuid=uuuid)
        except Product.DoesNotExist:
            return Response({"error": "Not found"}, status=404)
        
        serializer = ProductSerializer(product)
        return Response(serializer.data)
    
class ProductDetailAPIView(APIView):
    def get_object(self, uuuid):
        return get_object_or_404(
            Product.objects.select_related('category', 'model')
            .prefetch_related('images'), uuid=uuuid
        )
    def get(self, request, uuuid):
        serializer = ProductDetailSerializer(self.get_object(uuuid))
        return Response(serializer.data)
    
    def put(self, request, uuuid):
        product = self.get_object(uuuid)
        serializer = ProductDetailSerializer(product, data=request.data)
        # обновление продукта, дата это формат получения данных
        if serializer.is_valid():
            serializer.save()
            cache.delete("product_list")  
            # очищаем кэш после обновления продукта
            return Response(serializer.data)
        return Response({"error": "Not found"}, status=400)
    
    def patch(self, request, uuuid):
        product = self.get_object(uuuid)
        serializer = ProductDetailSerializer(product, data=request.data, partial=True)
        # частичное обновление продукта
        if serializer.is_valid():
            serializer.save()
            cache.delete("product_list")  
            # очищаем кэш после частичного обновления продукта
            return Response(serializer.data)
        return Response({"error": "Not found"}, status=404)
    
    def delete(self, request, uuuid):
        self.get_object(uuuid).delete()
        cache.delete("product_list")
        return Response(status=204)

