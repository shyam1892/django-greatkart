from django.db import models

class Category(models.Model):
  category_name = models.CharField(max_length=100, unique=True)
  slug = models.SlugField(unique=True)
  description = models.TextField()
  cat_image = models.ImageField(upload_to='photos/categories', blank=True)

  class Meta:
    verbose_name = 'category'
    verbose_name_plural = 'categories'

  def get_url(self):
    from django.urls import reverse
    return reverse('products_by_category', args=[self.slug])
    
  def __str__(self):
    return self.category_name