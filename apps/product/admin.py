from django.contrib import admin
from apps.product.models import Category, Models, Product, ProductImage

admin.site.register(Category)
admin.site.register(Models)
admin.site.register(Product)
admin.site.register(ProductImage)
# Register your models here.
