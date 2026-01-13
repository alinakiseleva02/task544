from django.contrib import admin
from .models import Product, Size

class SizeInline(admin.TabularInline):
    model = Size
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'article', 'price', 'get_sizes']
    list_filter = ['price']
    search_fields = ['name', 'article', 'description']
    inlines = [SizeInline]
    
    def get_sizes(self, obj):
        sizes = obj.sizes.all()
        return ", ".join([size.size_value for size in sizes])
    get_sizes.short_description = "Размеры"

@admin.register(Size)
class SizeAdmin(admin.ModelAdmin):
    list_display = ['product', 'size_value']
    list_filter = ['product']
    search_fields = ['product__name', 'size_value']