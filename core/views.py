from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum
from django.utils.timezone import now
from django.shortcuts import render
from .models import MenuItem
from core.models import DeliveryPartner
from django.shortcuts import redirect
from .models import Order
from .models import Order, OrderItem, Cart, CartItem
from django.contrib import messages
from .models import Order, DeliveryPartner
from core.models import Restaurant, Order


from .models import (
    Restaurant,
    MenuItem,
    Cart,
    CartItem,
    Order,
    OrderItem,
    DeliveryPartner
)

# ==================================================
# AUTHENTICATION VIEWS
# ==================================================
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup')

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('home')

    return render(request, 'signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            next_url = request.GET.get('next') or request.POST.get('next') or 'home'
            return redirect(next_url)
        messages.error(request, 'Invalid credentials')
        return redirect('login')
    next_url = request.GET.get('next', '')
    return render(request, 'login.html', {'next': next_url})


def logout_view(request):
    logout(request)
    return redirect('home')


# ==================================================
# HOME & RESTAURANTS
# ==================================================
# HOME PAGE
def home(request):
    # Get all available menu items
    menu_items = MenuItem.objects.filter(available=True)
    return render(request, 'core/home.html', {'menu_items': menu_items})

def restaurant_detail(request, id):
    restaurant = get_object_or_404(Restaurant, id=id)
    menu_items = MenuItem.objects.filter(restaurant=restaurant, available=True)
    search_query = request.GET.get('q')
    if search_query:
        menu_items = menu_items.filter(name__icontains=search_query)
    return render(request, 'restaurant_detail.html', {'restaurant': restaurant, 'menu_items': menu_items})


def restaurant_list(request):
    cuisine = request.GET.get('cuisine')
    veg_filter = request.GET.get('veg')
    price_range = request.GET.get('price')
    sort_by = request.GET.get('sort')

    restaurants = Restaurant.objects.filter(is_approved=True)
    if cuisine:
        restaurants = restaurants.filter(cuisine__iexact=cuisine)
    if veg_filter:
        restaurants = restaurants.filter(is_veg=(veg_filter.lower() == 'true'))
    if price_range:
        restaurants = restaurants.filter(price_range__iexact=price_range)

    if sort_by == 'delivery_time':
        restaurants = restaurants.order_by('delivery_time')
    elif sort_by == 'popularity':
        restaurants = restaurants.order_by('-popularity')
    elif sort_by == 'rating':
        restaurants = restaurants.order_by('-rating')

    return render(request, 'restaurant_list.html', {
        'restaurants': restaurants,
        'selected_cuisine': cuisine or '',
        'selected_veg': veg_filter or '',
        'selected_price': price_range or '',
        'selected_sort': sort_by or '',
    })


# ==================================================
# RESTAURANT DASHBOARD
# ==================================================
@login_required
def restaurant_dashboard(request):

    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        return render(request, "restaurant/no_restaurant.html")

    orders = Order.objects.filter(restaurant=restaurant).order_by("-id")

    context = {
        "restaurant": restaurant,
        "orders": orders
    }

    return render(request, "restaurant/dashboard.html", context)
@login_required
def restaurant_dashboard(request):

    try:
        restaurant = request.user.restaurant
    except Restaurant.DoesNotExist:
        return render(request, "restaurant/no_restaurant.html")

    orders = Order.objects.filter(
        restaurant=restaurant
    ).order_by("-id")

    # ✅ REQUIRED for Assign Feature
    partners = DeliveryPartner.objects.all()

    context = {
        "restaurant": restaurant,
        "orders": orders,
        "partners": partners,   # ⭐ IMPORTANT
    }

    return render(request, "restaurant/dashboard.html", context)

@login_required
def restaurant_register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        location = request.POST.get('location')
        cuisine = request.POST.get('cuisine')
        price_range = request.POST.get('price_range')
        is_veg = request.POST.get('is_veg') == 'on'
        image = request.FILES.get('image')

        Restaurant.objects.create(
            owner=request.user,
            name=name,
            description=description,
            location=location,
            cuisine=cuisine,
            price_range=price_range,
            is_veg=is_veg,
            image=image
        )
        messages.success(request, "Restaurant registered successfully")
        return redirect('restaurant_dashboard')

    return render(request, 'restaurant_register.html')


@login_required
def add_menu_item(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id, owner=request.user)
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        is_veg = request.POST.get('is_veg') == 'on'
        image = request.FILES.get('image')

        MenuItem.objects.create(
            restaurant=restaurant,
            name=name,
            price=price,
            is_veg=is_veg,
            image=image
        )
        messages.success(request, "Menu item added successfully")
        return redirect('restaurant_dashboard')

    return render(request, 'add_menu_item.html', {'restaurant': restaurant})


# ==================================================
# CART VIEWS
# ==================================================
@login_required
def add_to_cart(request, item_id):
    menu_item = get_object_or_404(MenuItem, id=item_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, menu_item=menu_item)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart_view')


@login_required
def cart_view(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    total = sum(item.total_price() for item in items)
    return render(request, 'cart.html', {'cart': cart, 'items': items, 'total': total})


@login_required
def increase_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.quantity += 1
    cart_item.save()
    return redirect('cart_view')


@login_required
def decrease_quantity(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart_view')


@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    return redirect('cart_view')


# ==================================================
# CHECKOUT & ORDER
# ==================================================
@login_required
def checkout(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    if not items.exists():
        return redirect('home')
    total = sum(item.total_price() for item in items)
    return render(request, 'checkout.html', {'items': items, 'total': total})


@login_required
def place_order(request):

    cart = Cart.objects.get(user=request.user)
    items = cart.items.all()

    if not items:
        return redirect("checkout")

    # ✅ FIXED FIELD NAME
    total = sum(item.menu_item.price * item.quantity for item in items)

    first_item = items.first()
    restaurant = first_item.menu_item.restaurant

    order = Order.objects.create(
        user=request.user,
        customer_name=request.user.username,
        customer_phone="0000000000",
        delivery_address="Default Address",
        restaurant=restaurant,
        total_price=total,
        status="Placed"
    )

    for item in items:
        OrderItem.objects.create(
            order=order,
            menu_item=item.menu_item,
            quantity=item.quantity,
            price=item.menu_item.price
        )

    items.delete()

    return redirect("order_success")

@login_required
def order_history(request):
    # Here is where you fetch the orders for the logged-in user
    orders = request.user.orders.all().order_by('-created_at')  # <-- add here
    context = {
        "orders": orders
    }
    return render(request, "core/order_history.html", context)


@login_required
def track_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'track_order.html', {'order': order})


@login_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == 'POST':
        order.status = request.POST.get('status')
        order.save()
        return redirect('restaurant_dashboard')
    return render(request, 'update_order_status.html', {'order': order})


# ==================================================
# ADMIN DASHBOARD
# ==================================================
@staff_member_required
def admin_dashboard(request):
    pending_restaurants = Restaurant.objects.filter(is_approved=False)
    pending_partners = DeliveryPartner.objects.filter(is_approved=False)
    users = User.objects.all()

    return render(request, 'admin_dashboard.html', {
        'pending_restaurants': pending_restaurants,
        'pending_partners': pending_partners,
        'users': users
    })


@login_required
def assign_order(request, order_id):

    if request.method != "POST":
        messages.error(request, "Invalid request.")
        return redirect("restaurant_dashboard")

    partner_id = request.POST.get("partner_id")

    order = get_object_or_404(Order, id=order_id)

    partner = DeliveryPartner.objects.filter(id=partner_id).first()

    if not partner:
        messages.error(request, "Delivery partner not found.")
        return redirect("restaurant_dashboard")

    # ✅ CORRECT FIELD NAME
    order.delivery_partner = partner

    order.status = "Assigned"
    order.save()

    messages.success(request, "Partner assigned successfully.")
    return redirect("restaurant_dashboard")

@staff_member_required
def approve_partner(request, partner_id):
    partner = get_object_or_404(DeliveryPartner, id=partner_id)
    partner.is_approved = True
    partner.save()
    messages.success(request, f"{partner.user.username} approved as delivery partner.")
    return redirect('admin_dashboard')


@staff_member_required
def approve_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    restaurant.is_approved = True
    restaurant.save()
    messages.success(request, f"Restaurant '{restaurant.name}' has been approved.")
    return redirect('admin_dashboard')


@staff_member_required
def user_growth(request):
    today = now().date()
    month = now().month
    year = now().year

    total_users = User.objects.count()
    users_today = User.objects.filter(date_joined__date=today).count()
    users_this_month = User.objects.filter(date_joined__year=year, date_joined__month=month).count()
    recent_users = User.objects.order_by('-date_joined')[:5]

    return render(request, 'user_growth.html', {
        'total_users': total_users,
        'users_today': users_today,
        'users_this_month': users_this_month,
        'recent_users': recent_users
    })


# ==================================================
# DELIVERY PARTNER VIEWS
# ==================================================
def partner_signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(username=username, password=password)

        # IMPORTANT: create DeliveryPartner profile
        DeliveryPartner.objects.create(user=user)

        messages.success(request, "Partner account created successfully!")
        return redirect('partner_login')

    return render(request, 'restaurant/partner_signup.html')
@login_required
def partner_dashboard(request):
    print("PARTNER DASHBOARD VIEW RUNNING")   # ← ADD THIS

    try:
        partner = DeliveryPartner.objects.get(user=request.user)
    except DeliveryPartner.DoesNotExist:
        messages.error(request, "Not a partner")
        return redirect('home')

    orders = Order.objects.filter(delivery_partner=partner)

    print("Orders Count:", orders.count())    # ← ADD THIS

    return render(request, 'restaurant/partner_dashboard.html', {
        'orders': orders
    })



@login_required
def partner_order_history(request):
    partner = request.user.delivery_partner
    orders = partner.orders.order_by('-created_at')
    return render(request, 'partner_order_history.html', {'orders': orders})


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)

            # Role-based redirection
            if hasattr(user, 'deliverypartner'):
                return redirect('partner_dashboard')   # URL name for partner dashboard
            elif hasattr(user, 'restaurant'):
                return redirect('restaurant_dashboard')  # URL name for restaurant dashboard
            elif user.is_superuser:
                return redirect('admin_dashboard')   # admin dashboard
            else:
                return redirect('home')  # general user
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login.html')

def partner_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('partner_dashboard')  # VERY IMPORTANT
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'restaurant/partner_login.html')

@login_required
def update_order_status(request, order_id):

    try:
        partner = DeliveryPartner.objects.get(user=request.user)
    except DeliveryPartner.DoesNotExist:
        messages.error(request, "Delivery partner profile not found.")
        return redirect("partner_dashboard")

    # VERY IMPORTANT FILTER
    order = get_object_or_404(
        Order,
        id=order_id,
        delivery_partner=partner
    )

    if request.method == "POST":
        new_status = request.POST.get("status")

        if not new_status:
            messages.error(request, "No status selected.")
            return redirect("partner_dashboard")

        valid_statuses = [
            "Assigned",
            "Out for Delivery",
            "Delivered"
        ]

        if new_status not in valid_statuses:
            messages.error(request, "Invalid status.")
            return redirect("partner_dashboard")

        order.status = new_status
        order.save()

        messages.success(
            request,
            f"Order #{order.id} updated to {new_status}"
        )

    return redirect("partner_dashboard")

def order_success(request):
    return render(request, "order_success.html")
