from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.conf import settings
from django.db import transaction
import stripe
import json

from .models import Product, Category, Cart, Order, OrderItem, UserProfile
from .forms import UserProfileForm, CheckoutForm

stripe.api_key = settings.STRIPE_SECRET_KEY

def home(request):
    featured_products = Product.objects.filter(is_active=True)[:8]
    categories = Category.objects.all()
    return render(request, 'store/home.html', {
        'featured_products': featured_products,
        'categories': categories
    })

def products(request):
    category_slug = request.GET.get('category')
    search_query = request.GET.get('search')
    
    products = Product.objects.filter(is_active=True)
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    if search_query:
        products = products.filter(name__icontains=search_query)
    
    categories = Category.objects.all()
    
    return render(request, 'store/products.html', {
        'products': products,
        'categories': categories,
        'current_category': category_slug,
        'search_query': search_query
    })

@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.total_price for item in cart_items)
    
    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'total': total
    })

@login_required
@require_POST
def add_to_cart(request):
    product_id = request.POST.get('product_id')
    quantity = int(request.POST.get('quantity', 1))
    
    product = get_object_or_404(Product, id=product_id)
    
    if quantity > product.stock:
        return JsonResponse({'error': f'Only {product.stock} items available'})
    
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': quantity}
    )
    
    if not created:
        cart_item.quantity += quantity
        if cart_item.quantity > product.stock:
            cart_item.quantity = product.stock
        cart_item.save()
    
    return JsonResponse({
        'success': True,
        'message': f'Added {product.name} to cart'
    })

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(Cart, id=item_id, user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart')
    return redirect('cart')

@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)
    if not cart_items:
        messages.error(request, 'Your cart is empty')
        return redirect('cart')
    
    total = sum(item.total_price for item in cart_items)
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            try:
                # Create Stripe PaymentIntent
                intent = stripe.PaymentIntent.create(
                    amount=int(total * 100),  # Stripe uses cents
                    currency='usd',
                    metadata={'user_id': request.user.id}
                )
                
                # Create order
                with transaction.atomic():
                    order = Order.objects.create(
                        user=request.user,
                        total_amount=total,
                        stripe_payment_intent=intent.id,
                        shipping_address=form.cleaned_data['shipping_address']
                    )
                    
                    # Create order items and update stock
                    for cart_item in cart_items:
                        OrderItem.objects.create(
                            order=order,
                            product=cart_item.product,
                            quantity=cart_item.quantity,
                            price=cart_item.product.price
                        )
                        
                        # Update product stock
                        product = cart_item.product
                        product.stock -= cart_item.quantity
                        product.save()
                    
                    # Clear cart
                    cart_items.delete()
                
                return render(request, 'store/payment.html', {
                    'client_secret': intent.client_secret,
                    'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY,
                    'order': order
                })
                
            except stripe.error.StripeError as e:
                messages.error(request, f'Payment error: {e}')
    else:
        form = CheckoutForm()
    
    return render(request, 'store/checkout.html', {
        'form': form,
        'cart_items': cart_items,
        'total': total
    })

@login_required
def profile(request):
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)
    
    orders = Order.objects.filter(user=request.user)
    
    return render(request, 'store/profile.html', {
        'form': form,
        'orders': orders
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def chatbot(request):
    return render(request, 'store/chatbot.html')