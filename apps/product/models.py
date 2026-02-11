from django.db import models
import uuid
# uuid - это универсальный уникальный идентификатор (артикул)

# Модель категории продукта
class Category(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='Название'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категорий'

# Модель модели продукта
class Models(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='Название'
    )
    category = models.ForeignKey(
        Category, verbose_name='Category',
        on_delete=models.CASCADE,
        related_name='category', 
        blank=True, null=True
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Модел'
        verbose_name_plural = 'Модели'

# Модель продукта
class Product(models.Model):
    # это поле для уникального идентификатора (артикул)
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        verbose_name='UUID'
    )
    # категория товара
    category = models.ForeignKey(
        Category, verbose_name='Category',
        on_delete=models.CASCADE,
        related_name='category_products', 
        blank=True, null=True
    )
    # модель товара
    model = models.ForeignKey(
        Models, verbose_name='models',
        on_delete=models.CASCADE,
        related_name='models_products', 
        blank=True, null=True
    )
    # название товара
    title = models.CharField(
        max_length=155,
        verbose_name='Название'
    )
    # описание товара
    description = models.TextField(
        verbose_name='Описание товара'
    )
    # цена товара
    price = models.IntegerField(
        verbose_name='Цена Товара'
    )
    # дата создания товара
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создание'
    )
    # размер товара
    size = models.CharField(
        max_length=55,
        verbose_name='Размер'
    )
    # активен ли товар
    is_active = models.BooleanField(
        default=True,
        verbose_name='Актив'
    )
    # избранные товары
    is_favorite = models.BooleanField(
        default=False,
        verbose_name='Избранные'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'


# Модель для хранения изображений продуктов
class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='Продукт'
    )
    image = models.ImageField(
        upload_to='product_images/',
        verbose_name='Изображение'
    )

    class Meta:
        verbose_name = 'Фото продукта'
        verbose_name_plural = 'Фото продуктов'



