from django.contrib import admin
from .models import Category
from django.utils.safestring import mark_safe
# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
  list_display = ('category_name', 'slug', 'category_image')
  prepopulated_fields = {'slug': ('category_name',)}
  search_fields = ('category_name',)
  ordering = ('category_name',)

  def category_image(self, obj):
    if obj.cat_image:
      return mark_safe(f'<img src="{obj.cat_image.url}" width="50" height="50" />')
    return "No Image"

admin.site.register(Category, CategoryAdmin)