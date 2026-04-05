import time
from urllib import request
from xmlrpc import client
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login
from .models import HeroSlider, AboutSection, Category, Product, Order 
from django.contrib import messages
import razorpay
from django.conf import settings
def home(request):
    sliders = HeroSlider.objects.filter(is_active=True)[:3]
    about = AboutSection.objects.filter(is_active=True).first()
    
    return render(request, "home.html", {
        "sliders": sliders,
        "about": about
    })
def offers(request):
    return render(request, 'store/offers.html')

def about(request):
    return render(request, 'store/about.html')

def contact(request):
    return render(request, 'store/contact.html')


from django.shortcuts import render

def category_page(request, category_slug):
    # This view renders the specific category page
    context = {'category': category_slug.replace('-', ' ').title()}
    return render(request, 'store/category.html', context)
from django.shortcuts import render

# Add this function
def category_detail(request, category_slug):
    # This captures the 'category_slug' from the URL
    context = {'category': category_slug}
    return render(request, 'store/category.html', context)

def profile(request):
    return render(request,'profile.html')

def eye_makeup(request):
    return render(request, 'eye_makeup.html')

def fragrance(request):
    return render(request, 'fragrance.html')

def hair_care(request):
    return render(request, 'hair_care.html')

def lipsticks(request):
    return render(request, 'lipsticks.html')

def nails(request):
    return render(request, 'nails.html')

def skincare(request):
    return render(request, 'skincare.html')
def cart(request):
    return render(request, 'cart.html')
from django.shortcuts import render
from .models import Slider

def offers(request):
    sliders = Slider.objects.all().order_by('order')
    return render(request, 'offers.html', {'sliders': sliders})
def about(request):
    return render(request, 'about.html')
def contact(request):
    # CORRECT: Django already looks inside 'templates/' folders
    return render(request, 'contact.html') 

def track_order_view(request):
    # This renders track.html as requested
    return render(request, 'track.html')

def track_order(request, order_no):
    order = get_object_or_404(Order, order_number=order_no)
    # Define order for the progress bar logic
    status_steps = ['ordered', 'processing', 'shipped', 'out_for_delivery']
    current_step = status_steps.index(order.status)
    
    return render(request, 'track.html', {
        'order': order,
        'current_step': current_step
    })

def cart(request):
    return render(request,'cart.html')


def process_payment(request):
    if request.method == 'POST':
        # Simulate processing delay
        time.sleep(2) 
        
        # Accessing data (e.g., if credit card was used)
        card_num = request.POST.get('card_num')
        
        # Redirect to a 'Thank You' or 'Success' page
        return render(request, 'success.html', {'card': card_num})
    
    return render(request, 'checkout.html')
def checkout_view(request):
    """Renders the payment page"""
    return render(request, 'checkout.html')

def process_payment(request):
    """Handles the form submission with loading/rendering logic"""
    if request.method == 'POST':
        # Identify which button/method was selected
        payment_method = request.POST.get('payment_method')

        if payment_method == 'card':
            card_number = request.POST.get('card_number')
            # Logic for Card Processing...
            
        elif payment_method == 'netbanking':
            bank_name = request.POST.get('bank_name')
            # Logic for Net Banking...
            
        elif payment_method == 'upi':
            upi_app = request.POST.get('upi_app')
            # Logic for UPI...

        # After processing, render to the success page
        # In a real app, you would save the Order to the database here
        return render(request, 'order_success.html', {'method': payment_method})

    return redirect('checkout_view')

def order_success(request):
    """The page the user sees after the loader finishes"""
    return render(request, 'order_success.html')

# views.py
def track_order(request, order_no=None):
    if order_no:
        # logic for tracking a specific order
        pass
    else:
        # logic for showing a search form or general track page
        pass
def order_success(request):
    # Make sure you are fetching the order and adding it to context
    order = Order.objects.latest('created_at') 
    return render(request, 'order_success.html', {'order': order}) # 'order' must be here
# store/views.py
def track_order(request, order_no=None):
    if order_no:
        # Logic to find and show a specific order
        return render(request, 'track.html', {'order_no': order_no})
    else:
        # Logic for a general tracking page (e.g., showing a search box)
        return render(request, 'track.html')


# 1. This view renders the 6-product grid
def eye_makeup_view(request):
    # Mock data representing the 6 products in your image
    products = eye_makeup
    brands = ["Glowify", "LuxeAura", "Velveté", "Elan Beauty", "AuraCare"]
    
    context = {
        'products': products,
        'brands_list': brands,
    }
    return render(request, 'eye_makeup.html', context)

def product_detail_view(request, pk):

    return render(request, 'product_detail.html') 
def fragrance(request):
    products = fragrance
    brands = ["Glowify", "LuxeAura", "Velveté", "Elan Beauty", "AuraCare"]
    
    context = {
        'products': products,
        'brands_list': brands,
    }
    return render(request, 'fragrance.html', context)

# 2. This view handles the page the FIRST card navigates to
def product_detail_view(request, pk):
    return render(request, 'product_detail.html') 
def product_detail(request, pk):
    # Fetch your product here: product = Product.objects.get(pk=pk)
    if request.method == "POST":
        quantity = request.POST.get('quantity')
        shade = request.POST.get('shade')
        # Logic to add to session or database cart goes here
        return redirect('cart_page') # Redirects to your cart view
    return render(request, 'product_detail.html')

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == "POST":
        quantity = request.POST.get('quantity')
        # Logic to save to session or database cart goes here...
        
        # This line is what "renders" the cart page by redirecting to its URL
        return redirect('cart_page') 

    return render(request, 'product_detail.html', {'product': product})

def cart_view(request):
    # Logic to fetch cart items goes here
    return render(request, 'cart.html')


def product_details(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, "store/product_details.html", {
        "product": product
    })
def login_view(request):
    if request.method == "POST":
        u = request.POST.get('username')
        p = request.POST.get('password')
        
        # Authenticate the user
        user = authenticate(request, username=u, password=p)
        
        if user is not None:
            login(request, user)
            messages.success(request, "Login Successful!")
            return redirect('profile') # This redirects to profile.html
        else:
            messages.error(request, "Invalid username or password.")
            
    return render(request, 'base.html')

# Check your function definition line:
def login_view(request):  # <--- MUST HAVE 'request' HERE
    # ... your logic ...
    messages.success(request, "Login Successful!") 
    return redirect('profile')
def checkout(request):
    amount = 500 * 100 # ₹500 in paise
    
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    # Order create pannumbodu 'payment_capture' mukkiyam
    data = {
        "amount": amount,
        "currency": "INR",
        "receipt": "order_rcptid_11",
        "payment_capture": 1 
    }

    try:
        order = client.order.create(data=data)
        context = {
            'order': order,
            'amount': amount,
            'razorpay_key_id': settings.RAZORPAY_KEY_ID,
        }
        return render(request, 'checkout.html', context)
    except Exception as e:
        print(f"Razorpay Error: {e}")
        return render(request, 'error.html', {'error': str(e)})


def checkout(request):
    # 1. Amount-a Paise-ku mathunga (Example: 500 INR = 50000 Paise)
    amount = 500 * 100 

    # 2. Razorpay Client initialize pannunga
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    # 3. Order create pannumbodu 'payment_capture': 1 nu kudunga
    data = {
        "amount": amount,
        "currency": "INR",
        "receipt": "order_rcptid_11",
        "payment_capture": 1  # Idhu mukkiyam
    }

    try:
        payment = client.order.create(data=data)
        # Inga unga payment details-a template-ku anupunga
        return render(request, 'checkout.html', {'payment': payment})
    except Exception as e:
        # Error vandha print panni paarunga
        print(e)
        return render(request, 'error.html', {'error': str(e)})
    return render(request, "checkout.html", context)


def payment_success(request):
    return render(request, 'payment_success.html')

def create_payment(request):

    if request.method == "POST":

        amount = 1698   # your total (example)

        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID,
                  settings.RAZORPAY_KEY_SECRET)
        )

        payment = client.order.create({
            "amount": int(amount) * 100,
            "currency": "INR",
            "payment_capture": "1"
        })

        context = {
            "payment": payment,
            "razorpay_key": settings.RAZORPAY_KEY_ID,
            "amount": amount
        }

        return render(request, "razorpay_payment.html", context)
    

    from django.views.decorators.csrf import csrf_exempt

    @csrf_exempt
    def payment_success(request):
       return render(request, "payment_success.html")
    def cart(request):
        return render(request, 'cart.html')
    
    import razorpay
from django.conf import settings
from django.http import JsonResponse
import json

def create_order(request):

    data = json.loads(request.body)
    amount = data.get("amount")

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID,
              settings.RAZORPAY_KEY_SECRET)
    )

    payment = client.order.create({
        "amount": int(amount) * 100,
        "currency": "INR",
        "payment_capture": 1
    })

    return JsonResponse(payment)
def payment_success(request):
    payment_id = request.GET.get('payment_id')
    # You can perform backend verification here if needed
    return render(request, 'payment_success.html', {'payment_id': payment_id})
def checkout(request):
    total_amount = 500 # or your calculation
    return render(request, 'checkout.html', {'total': total_amount}) # You sent 'total', not 'payment'
def checkout(request):
    amount_in_rupees = 500
    amount_in_paise = int(amount_in_rupees * 100) # Convert to integer paise
    return render(request, 'checkout.html', {'payment_amount': amount_in_paise})


def checkout(request):
    # Dummy calculation (Ninga real database use panna anga irunthu edunga)
    # Ippo unga template-la {{ total }} nu irukura idathula 500 nu varum
    amount_in_rupees = 500  
    
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    # Razorpay Order Create panrom
    data = {
        "amount": amount_in_rupees * 100,  # ₹500 * 100 = 50000 paise
        "currency": "INR",
        "payment_capture": "1"
    }
    payment = client.order.create(data=data)

    # Inga dhaan 'total' matrum 'payment_amount' template-ku pogudhu
    context = {
        "payment": payment, # Idhu payment.id ku udhavum
        "total": amount_in_rupees,
        "payment_amount": amount_in_rupees * 100, # Razorpay JS ku
    }
    
    return render(request, "checkout.html", context)
def payment_success(request):
    # Get the payment ID from the URL parameters
    payment_id = request.GET.get('payment_id', 'N/A')
    
    return render(request, 'payment_success.html', {'payment_id': payment_id})
def checkout(request):
    # Get total from URL parameter (e.g., /checkout/?amt=1200)
    # Default-ah 0 vechukalam
    amount_from_url = request.GET.get('amt', 0)
    
    try:
        amount = int(float(amount_from_url))
    except:
        amount = 0

    if amount > 0:
        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )
        # Dynamic amount-la order create aagum
        payment = client.order.create({
            "amount": amount * 100, # Paisa conversion
            "currency": "INR",
            "payment_capture": "1"
        })
    else:
        payment = None

    context = {
        "payment": payment,
        "total": amount,
        "payment_amount": amount * 100,
    }
    return render(request, "checkout.html", context)
from django.shortcuts import redirect

def add_to_cart(request, product_id):
    # ... your logic to add the item to the cart ...
    
    # This sends the user back to the exact page they came from
    return redirect(request.META.get('HTTP_REFERER', 'store:product_list'))
