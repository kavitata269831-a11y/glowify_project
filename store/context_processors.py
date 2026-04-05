from .models import Category
from .models import SiteConfiguration
def category_context(request):
    return {
        'all_categories': Category.objects.all()
    }
def site_config(request):
    return {'config': SiteConfiguration.objects.first()}