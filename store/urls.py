from django.urls import path
from.import views

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:category_slug>/', views.category_detail, name='category'),
    path('eye-makeup/', views.eye_makeup_view, name='eye_makeup'),
    path('fragrance/', views.fragrance, name='fragrance'),
    path('hair-care/', views.hair_care, name='hair_care'),
    path('lipsticks/', views.lipsticks, name='lipsticks'),
    path('nails/', views.nails, name='nails'),
    path('skincare/', views.skincare, name='skincare'),
    path('offers/', views.offers, name='offers'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('profile/', views.profile, name='profile'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('track-order/', views.track_order, name='track_order'),
    path('product/<int:id>/', views.product_details, name="product_details"),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    # Payment related
    path('create-payment/', views.create_payment, name='create_payment'), 
    path('payment-success/', views.payment_success, name='payment_success'),
]
