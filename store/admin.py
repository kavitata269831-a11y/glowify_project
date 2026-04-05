from django.contrib import admin
from .models import HeroSlider, AboutSection, Category, Slider, Product

admin.site.register(HeroSlider)
admin.site.register(AboutSection)
@admin.register(Category)

class CategoryAdmin(admin.ModelAdmin):
    # This automatically fills the slug field based on the name
    prepopulated_fields = {'slug': ('name',)} 
    list_display = ['name', 'slug']
admin.site.register(Slider)

