from django.urls import path
from . import views
from . import views_admin

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('payment/callback/', views.payment_callback, name='payment_callback'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.user_profile, name='user_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('settings/', views.user_settings, name='user_settings'),
    path('search/', views.search_products, name='search_products'),

    # Admin URLs
    path('dashboard/', views_admin.admin_dashboard, name='admin_dashboard'),
    path('products/', views_admin.manage_products, name='manage_products'),
    path('orders/', views_admin.manage_orders, name='manage_orders'),
    path('mark-delivered/<int:order_id>/', views_admin.mark_order_delivered, name='mark_order_delivered'),
    path('users/', views_admin.manage_users, name='manage_users'),
    path('reviews/', views_admin.manage_reviews, name='manage_reviews'),
    path('wishlist/', views_admin.manage_wishlist, name='manage_wishlist'),
]
