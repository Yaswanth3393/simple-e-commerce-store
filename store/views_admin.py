from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Product, Order, OrderItem, UserProfile, Review, Wishlist

def is_admin(user):
    return user.is_staff

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_users = UserProfile.objects.count()
    total_reviews = Review.objects.count()
    total_wishlist = Wishlist.objects.count()

    recent_orders = Order.objects.order_by('-created_at')[:5]
    recent_reviews = Review.objects.order_by('-created_at')[:5]

    context = {
        'total_products': total_products,
        'total_orders': total_orders,
        'total_users': total_users,
        'total_reviews': total_reviews,
        'total_wishlist': total_wishlist,
        'recent_orders': recent_orders,
        'recent_reviews': recent_reviews,
    }
    return render(request, 'store/admin_dashboard.html', context)

@login_required
@user_passes_test(is_admin)
def manage_products(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'store/manage_products.html', {'products': products})

@login_required
@user_passes_test(is_admin)
def manage_orders(request):
    orders = Order.objects.all().order_by('-created_at')
    # Get COD orders that are pending
    cod_orders = Order.objects.filter(payment_method='cod', payment_status='pending').order_by('-created_at')
    return render(request, 'store/manage_orders.html', {'orders': orders, 'cod_orders': cod_orders})

@login_required
@user_passes_test(is_admin)
def manage_users(request):
    profiles = UserProfile.objects.all().order_by('-created_at')
    return render(request, 'store/manage_users.html', {'profiles': profiles})

@login_required
@user_passes_test(is_admin)
def manage_reviews(request):
    reviews = Review.objects.all().order_by('-created_at')
    return render(request, 'store/manage_reviews.html', {'reviews': reviews})

@login_required
@user_passes_test(is_admin)
def manage_wishlist(request):
    wishlist_items = Wishlist.objects.all().order_by('-added_at')
    return render(request, 'store/manage_wishlist.html', {'wishlist_items': wishlist_items})

@login_required
@user_passes_test(is_admin)
def mark_order_delivered(request, order_id):
    from django.http import JsonResponse
    from django.views.decorators.csrf import csrf_exempt
    from django.utils.decorators import method_decorator

    if request.method == 'POST':
        try:
            order = get_object_or_404(Order, id=order_id)
            if order.payment_method == 'cod' and order.payment_status == 'pending':
                order.payment_status = 'paid'
                order.save()
                return JsonResponse({'success': True, 'message': 'Order marked as delivered and payment collected.'})
            else:
                return JsonResponse({'success': False, 'message': 'Order is not eligible for delivery marking.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    return JsonResponse({'success': False, 'message': 'Invalid request method.'})
