from django.db import models

class Product(models.Model):

    name = models.CharField(max_length=200, verbose_name="Наименование")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    article = models.CharField(max_length=50, unique=True, verbose_name="Артикул")
    description = models.TextField(verbose_name="Описание")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Изображение")
    
    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.article})"

class Size(models.Model):

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sizes', verbose_name="Товар")
    size_value = models.CharField(max_length=10, verbose_name="Размер")
    
    class Meta:
        verbose_name = "Размер"
        verbose_name_plural = "Размеры"
        ordering = ['product', 'size_value']
        unique_together = ['product', 'size_value']
    
    def __str__(self):
        return f"{self.product.name} - {self.size_value}"
