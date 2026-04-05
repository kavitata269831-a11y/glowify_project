from django.db import models
from django.utils.text import slugify
class HeroSlider(models.Model):
    button_text = models.CharField(max_length=50)
    image = models.ImageField(upload_to='slider/')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
class AboutSection(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image1 = models.ImageField(upload_to='about/')
    image2 = models.ImageField(upload_to='about/')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='product_images/')
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
class SiteConfiguration(models.Model):
    site_name = models.CharField(max_length=255, default='Glowify')
    # Add other fields as needed

    def __str__(self):
        return self.site_name
    from django.db import models

class Slider(models.Model):
    title = models.CharField(max_length=100, blank=True) # For admin reference
    image = models.ImageField(upload_to='sliders/')
    order = models.IntegerField(default=0) # To control the sequence

    def __str__(self):
        return self.title

from django.db import models

class Order(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.full_name}"
class Product(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to="products/")
    price = models.DecimalField(max_digits=8, decimal_places=2)

    rating = models.FloatField(default=4.8)
    reviews = models.IntegerField(default=214)

    tagline = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.name
    
    
    class Order(models.Model):
        amount = models.IntegerField()
    razorpay_order_id = models.CharField(max_length=100, blank=True, null=True)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return str(self.id)