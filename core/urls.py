from django.urls import path
from django.contrib import admin
from django.urls import path, include
from . import views 

urlpatterns = [
    # ================= AUTH =================
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ================= HOME / RESTAURANTS =================
    path('', views.home, name='home'),
    path('restaurant/<int:id>/', views.restaurant_detail, name='restaurant_detail'),  # For viewing restaurant menu

    # ================= RESTAURANT DASHBOARD =================
    path('restaurant/dashboard/', views.restaurant_dashboard, name='restaurant_dashboard'),
    path('restaurant/register/', views.restaurant_register, name='restaurant_register'),
    path('restaurant/<int:restaurant_id>/add-item/', views.add_menu_item, name='add_menu_item'),

    # ================= CART =================
    path('cart/', views.cart_view, name='cart_view'),
    path('cart/add/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),
    path('cart/decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),

    # ================= CHECKOUT / ORDER =================
    path('checkout/', views.checkout, name='checkout'),
    path('order/place/', views.place_order, name='place_order'),
    path('order/history/', views.order_history, name='order_history'),
    path('order/track/<int:order_id>/', views.track_order, name='track_order'),
    path('order/update/<int:order_id>/', views.update_order_status, name='update_order_status'),
    path('order/success/', views.order_success, name='order_success'),


    # ================= ADMIN =================
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/user-growth/', views.user_growth, name='user_growth'),
    path('dashboard/assign-order/<int:order_id>/', views.assign_order, name='assign_order'),
    path('dashboard/approve-restaurant/<int:restaurant_id>/', views.approve_restaurant, name='approve_restaurant'),
    path('dashboard/approve-partner/<int:partner_id>/', views.approve_partner, name='approve_partner'),

    # ================= DELIVERY PARTNER =================
    path('partner/login/', views.partner_login, name='partner_login'),
    path('partner/signup/', views.partner_signup, name='partner_signup'),
    path('partner/dashboard/', views.partner_dashboard, name='partner_dashboard'),
    path('partner/orders/', views.partner_order_history, name='partner_order_history'),
    path('partner/dashboard/', views.partner_dashboard, name='partner_dashboard'),
    path('assign_order/<int:order_id>/', views.assign_order, name='assign_order'),
    path('order/history/', views.order_history, name='order_history'),  # Orders page
    path('order/place/', views.place_order, name='place_order'), 
    path('partner/update-order/<int:order_id>/', views.update_order_status, name='update_order_status'),
    path('update-order-status/<int:order_id>/', views.update_order_status, name='update_order_status'),

]
