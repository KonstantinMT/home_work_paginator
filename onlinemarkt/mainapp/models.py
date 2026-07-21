from django.db import models

# Create your models here.

class ProductCategory(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name='Категория Продукта'
    )


    def __str__(self):
        return self.name


    class Meta:
        verbose_name = 'Категория Продукта'
        verbose_name_plural = 'Категории Продуктов'


class ProductCard(models.Model):
    product_category = models.ForeignKey(
        'ProductCategory',
        on_delete=models.CASCADE,
        related_name='product_cards',
    )
    product_name = models.CharField(
        max_length=100,
        verbose_name="Название продукта"
    )
    product_description = models.TextField(
        verbose_name="Описание продукта"
    )
    product_price = models.IntegerField(
        verbose_name="Цена продукта"
    )


    def __str__(self):
        return self.product_name


    class Meta:
        verbose_name = 'Карточка товара'
        verbose_name_plural =  'Карточки товаров'
