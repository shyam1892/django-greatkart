from django.contrib import admin
from .models import Product
from django.utils.safestring import mark_safe

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
  list_display = ('product_name', 'product_image', 'price', 'stock', 'is_available', 'category', 'modified_date')
  prepopulated_fields = {'slug': ('product_name',)}
  list_editable = ('price', 'stock', 'is_available')
  search_fields = ('product_name', 'category__category_name')
  list_filter = ('is_available', 'category')

  def product_image(self, obj):
    return mark_safe(f'<img src="{obj.image.url}" width="50" height="50" />')

admin.site.register(Product, ProductAdmin)
