from django.contrib import admin
from .models import Product, CartItem, Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'size', 'quantity', 'price')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display  = ('product_id', 'name', 'gender', 'tag', 'available_sizes', 'price', 'in_stock', 'created_at')
    list_filter   = ('gender', 'tag', 'in_stock')
    search_fields = ('product_id', 'name', 'description')
    list_editable = ('price', 'in_stock')
    ordering      = ('gender', 'price')


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display  = ('user', 'product', 'size', 'quantity', 'added_at')
    list_filter   = ('added_at', 'size')
    search_fields = ('user__username', 'product__name')
    raw_id_fields = ('user', 'product')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display  = ('pk', 'user', 'total_price', 'status', 'created_at')
    list_filter   = ('status', 'created_at')
    search_fields = ('user__username',)
    list_editable = ('status',)
    inlines       = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display  = ('order', 'product', 'size', 'quantity', 'price')
    search_fields = ('product__name',)
