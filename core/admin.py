from django.contrib import admin
from .models import Restaurant, MenuItem, Order, OrderItem, Cart, CartItem, DeliveryPartner, Payment, Address, Category

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'delivery_partner', 'is_delivered', 'created_at')
    list_editable = ('is_delivered',)
    list_filter = ('is_delivered', 'created_at')
    search_fields = ('customer_name', 'delivery_partner__user__username')

admin.site.register(Restaurant)
admin.site.register(MenuItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(DeliveryPartner)
admin.site.register(Payment)
admin.site.register(Address)
admin.site.register(Category)

