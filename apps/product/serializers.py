from rest_framework import serializers

from apps.product.models import Category, Models, Product, ProductImage

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image']

class ProductSerializer(serializers.ModelSerializer):
    first_image = serializers.SerializerMethodField()


    class Meta:
        model = Product
        fields = [
            "id",
            "uuid",
            "title",
            "description",
            "price",
            "first_image"
        ]
    
    # этот метод чтобы всегда возвращалась первая картинка продукта
    def get_first_image(self, obj):
        first_image = obj.images.first()
        if first_image:
            return first_image.image.url
        return None

class ProductDetailSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    category_title = serializers.CharField(source='category.title', read_only=True)
    model_title = serializers.CharField(source='model.title', read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "uuid",
            "title",
            "description",
            "price",
            "created_at",
            "size",
            "is_favorite",
            "is_active",
            "images",
            "category_title",
            "model_title"
        ]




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


class PrpductCreateSerializer(serializers.ModelSerializer):
    images = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Product 
        fields = [
            'title', 'description', 'price', 'size',
            'category', 'model', 'images'
        ]
    
    def validate_title(self, value):
        if len(values) < 3:
            raise serializers.ValidationError("Название не может быть менимум 3 символа!")
        return value
    
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Цена должна быть больше 0!")
        return value
    
    def validate_size(self, value):
        if len (value) > 10:
            raise serializers.ValidationError("Размер слишком длинный!")
        return value
    
    def validate(self,attrs):
        category = attrs.get('category')
        model = attrs.get('model')

        if model and model.category != category:
            raise serializers.ValidationError(
                "Модель не принадлежит данной категории!"
            )
        
        return attrs
    
    def create(self, validated_data):
        images_data = validated_data.pop('images', [])
        product = Product.objects.create(**validated_data)

        for img in images_data:
            ProductImage.objects.create(product=product, image=img)
        
        return product