from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Product, Order, OrderItem, UserProfile, Review, Wishlist, SavedAddress
from decimal import Decimal
import requests
from django.core.files.base import ContentFile
from django.conf import settings
import os
import razorpay
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.db.models import Q

def product_list(request):
    category = request.GET.get('category')
    if category:
        products = Product.objects.filter(category=category)
    else:
        products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get('cart', {})
    if str(pk) in cart:
        cart[str(pk)] += 1
    else:
        cart[str(pk)] = 1
    request.session['cart'] = cart
    messages.success(request, f"{product.name} added to cart.")
    return redirect('product_list')

@login_required
def remove_from_cart(request, pk):
    cart = request.session.get('cart', {})
    if str(pk) in cart:
        if cart[str(pk)] > 1:
            cart[str(pk)] -= 1
        else:
            del cart[str(pk)]
        request.session['cart'] = cart
        messages.success(request, "Item removed from cart.")
    return redirect('view_cart')

@login_required
def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = Decimal('0.00')
    for pk, quantity in cart.items():
        product = get_object_or_404(Product, pk=int(pk))
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
    return render(request, 'store/cart.html', {'items': items, 'total': total})

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.error(request, "Your cart is empty.")
        return redirect('view_cart')

    items = []
    total = Decimal('0.00')
    for pk, quantity in cart.items():
        product = get_object_or_404(Product, pk=int(pk))
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'total': subtotal})

    # Get user's saved addresses
    saved_addresses = SavedAddress.objects.filter(user=request.user)

    if request.method == 'POST':
        # Check if user selected a saved address
        selected_address_id = request.POST.get('selected_address')
        if selected_address_id:
            # Use saved address
            try:
                saved_address = SavedAddress.objects.get(id=selected_address_id, user=request.user)
                full_name = saved_address.full_name
                email = request.POST.get('email', request.user.email)
                phone = saved_address.phone
                address_line_1 = saved_address.address_line_1
                address_line_2 = saved_address.address_line_2 or ''
                city = saved_address.city
                state = saved_address.state
                pincode = saved_address.pincode
                country = saved_address.country
            except SavedAddress.DoesNotExist:
                messages.error(request, "Selected address not found.")
                return redirect('checkout')
        else:
            # Use manually entered address
            full_name = request.POST['full_name']
            email = request.POST['email']
            phone = request.POST['phone']
            address_line_1 = request.POST['address_line_1']
            address_line_2 = request.POST.get('address_line_2', '')
            city = request.POST['city']
            state = request.POST['state']
            pincode = request.POST['pincode']
            country = request.POST['country']

        # Get selected payment method
        payment_method = request.POST.get('payment_method', 'card')

        # Create order with shipping address
        order = Order.objects.create(
            user=request.user,
            total=total,
            payment_method=payment_method,
            full_name=full_name,
            email=email,
            phone=phone,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            city=city,
            state=state,
            pincode=pincode,
            country=country
        )

        # Handle different payment methods
        if payment_method == 'cod':
            # Cash on Delivery - mark as pending payment
            order.payment_status = 'pending'
            order.save()

            # Create order items
            for pk, quantity in cart.items():
                product = get_object_or_404(Product, pk=int(pk))
                OrderItem.objects.create(order=order, product=product, quantity=quantity, price=product.price)

            # Clear cart
            request.session['cart'] = {}

            messages.success(request, "Order placed successfully! You will pay cash on delivery.")
            return render(request, 'store/checkout.html', {'order': order})

        # Check if Razorpay keys are configured (not placeholder values)
        elif settings.RAZORPAY_KEY_ID == 'rzp_test_your_key_id_here' or settings.RAZORPAY_KEY_SECRET == 'your_secret_key_here':
            # Skip payment gateway, mark order as paid directly for development
            order.payment_status = 'paid'
            order.save()

            # Create order items
            for pk, quantity in cart.items():
                product = get_object_or_404(Product, pk=int(pk))
                OrderItem.objects.create(order=order, product=product, quantity=quantity, price=product.price)

            # Clear cart
            request.session['cart'] = {}

            messages.success(request, "Order placed successfully! (Development mode - payment skipped)")
            return render(request, 'store/checkout.html', {'order': order})
        else:
            # Create Razorpay order
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            razorpay_order = client.order.create({
                'amount': int(total * 100),  # Amount in paisa
                'currency': 'INR',
                'payment_capture': '1'
            })

            order.razorpay_order_id = razorpay_order['id']
            order.save()

            # Clear cart
            request.session['cart'] = {}

            context = {
                'order': order,
                'razorpay_order_id': razorpay_order['id'],
                'razorpay_key_id': settings.RAZORPAY_KEY_ID,
                'amount': int(total * 100),
                'currency': 'INR',
                'callback_url': request.build_absolute_uri('/payment/callback/'),
            }

            return render(request, 'store/payment.html', context)

    return render(request, 'store/checkout.html', {
        'cart_items': items,
        'total': total,
        'saved_addresses': saved_addresses
    })

@csrf_exempt
def payment_callback(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        razorpay_order_id = data.get('razorpay_order_id')
        razorpay_payment_id = data.get('razorpay_payment_id')
        razorpay_signature = data.get('razorpay_signature')

        try:
            order = Order.objects.get(razorpay_order_id=razorpay_order_id)

            # Verify payment signature
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'razorpay_signature': razorpay_signature
            }

            try:
                client.utility.verify_payment_signature(params_dict)
                order.payment_status = 'paid'
                order.razorpay_payment_id = razorpay_payment_id
                order.save()
                return JsonResponse({'status': 'success', 'message': 'Payment successful'})
            except:
                order.payment_status = 'failed'
                order.save()
                return JsonResponse({'status': 'failed', 'message': 'Payment verification failed'})

        except Order.DoesNotExist:
            return JsonResponse({'status': 'failed', 'message': 'Order not found'})

    return JsonResponse({'status': 'failed', 'message': 'Invalid request'})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful.")
            return redirect('product_list')
    else:
        form = UserCreationForm()
    return render(request, 'store/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('product_list')
        else:
            messages.error(request, "Invalid credentials.")
    return render(request, 'store/login.html')

def user_logout(request):
    logout(request)
    return redirect('product_list')

@login_required
def user_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]  # Recent 5 orders
    return render(request, 'store/profile.html', {
        'profile': profile,
        'orders': orders
    })

@login_required
def edit_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # Update user basic info
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()

        # Update profile info
        profile.phone = request.POST.get('phone', '')
        profile.address_line_1 = request.POST.get('address_line_1', '')
        profile.address_line_2 = request.POST.get('address_line_2', '')
        profile.city = request.POST.get('city', '')
        profile.state = request.POST.get('state', '')
        profile.pincode = request.POST.get('pincode', '')
        profile.country = request.POST.get('country', 'India')

        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']

        profile.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('user_profile')

    return render(request, 'store/edit_profile.html', {'profile': profile})

@login_required
def user_settings(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # Handle settings updates
        if 'download_images' in request.POST:
            # Download and set product images
            download_product_images()
            messages.success(request, "Product images downloaded successfully!")
            return redirect('user_settings')

        # Handle other settings...

    return render(request, 'store/settings.html', {'profile': profile})

def search_products(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')

    products = Product.objects.all()

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query)
        )

    if category:
        products = products.filter(category=category)

    return render(request, 'store/search.html', {
        'products': products,
        'query': query,
        'selected_category': category
    })

def download_product_images():
    """Download sample images for products"""
    products = Product.objects.filter(image__isnull=True) | Product.objects.filter(image='')

    image_urls = {
        'electronics': [
            'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=400',
            'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400',
            'https://images.unsplash.com/photo-1541807084-5c52b6b3adef?w=400',
            'https://images.unsplash.com/photo-1583394838336-acd977736f90?w=400',
            'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400',
        ],
        'clothing': [
            'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400',
            'https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=400',
            'https://images.unsplash.com/photo-1445205170230-053b83016050?w=400',
            'https://images.unsplash.com/photo-1506629905607-0b5b8b5b4b4b?w=400',
            'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400',
        ],
        'books': [
            'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400',
            'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400',
            'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
            'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400',
        ],
        'home': [
            'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=400',
            'https://images.unsplash.com/photo-1556909114-4c36e8c4f4e8?w=400',
            'https://images.unsplash.com/photo-1556909114-4c36e8c4f4e8?w=400',
            'https://images.unsplash.com/photo-1556909114-4c36e8c4f4e8?w=400',
        ],
        'sports': [
            'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
            'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
            'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
            'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
        ],
    }

    for product in products:
        category_urls = image_urls.get(product.category, [])
        if category_urls:
            url = category_urls[product.id % len(category_urls)]
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    filename = f"{product.id}_{product.name.lower().replace(' ', '_')}.jpg"
                    product.image.save(filename, ContentFile(response.content), save=True)
            except:
                pass  # Skip if download fails
