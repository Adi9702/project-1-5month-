from django.urls import path
from apps.product.views import ProductListAPIView, ProductDetailAPIView, CategoryListAPIView, ModelsListAPIView

urlpatterns = [
    path("products/", ProductListAPIView.as_view(), name='product-list'),
    path("categories/", CategoryListAPIView.as_view(), name='category-list'),
    path("models/", ModelsListAPIView.as_view(), name='models-list'),
    path("products/<uuid:uuuid>/", ProductDetailAPIView.as_view(), name='product-detail'),
]