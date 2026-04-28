"""
/db-dashboard/ — Staff-only live database overview.
Shows all tables: Products, CartItems, Orders, OrderItems, Users, ChatMessages.
"""
from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, Count, Q
from .models import Product, CartItem, Order, OrderItem
from accounts.models import CustomUser
from chatbot.models import ChatMessage


@staff_member_required
def db_dashboard(request):
    # ── Products ──────────────────────────────────────────────────
    products = Product.objects.all()
    products_women = products.filter(gender='women')
    products_men   = products.filter(gender='men')

    # ── Carts ─────────────────────────────────────────────────────
    cart_items = CartItem.objects.select_related('user', 'product').order_by('-added_at')

    # ── Orders ────────────────────────────────────────────────────
    orders = Order.objects.select_related('user').prefetch_related('items__product').order_by('-created_at')
    order_stats = {
        'total': orders.count(),
        'pending':   orders.filter(status='pending').count(),
        'confirmed': orders.filter(status='confirmed').count(),
        'shipped':   orders.filter(status='shipped').count(),
        'delivered': orders.filter(status='delivered').count(),
        'revenue':   orders.aggregate(total=Sum('total_price'))['total'] or 0,
    }

    # ── Users ─────────────────────────────────────────────────────
    users = CustomUser.objects.all().order_by('-date_joined')

    # ── Chat Messages ─────────────────────────────────────────────
    chat_messages = ChatMessage.objects.select_related('user').order_by('-timestamp')[:100]

    # ── Summary stats ─────────────────────────────────────────────
    stats = {
        'products': products.count(),
        'in_stock': products.filter(in_stock=True).count(),
        'orders':   order_stats['total'],
        'revenue':  order_stats['revenue'],
        'users':    users.count(),
        'cart_items': cart_items.count(),
        'messages': ChatMessage.objects.count(),
    }

    return render(request, 'store/db_dashboard.html', {
        'stats': stats,
        'products_women': products_women,
        'products_men': products_men,
        'cart_items': cart_items,
        'orders': orders,
        'order_stats': order_stats,
        'users': users,
        'chat_messages': chat_messages,
    })
