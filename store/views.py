from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, CartItem, Order, OrderItem


# ── Gender select ──────────────────────────────────────────────
def gender_select(request):
    return render(request, 'store/gender_select.html')


def set_gender(request, gender):
    if gender not in ('women', 'men'):
        messages.error(request, 'Please choose a valid option.')
        return redirect('gender_select')

    request.session['gender'] = gender
    return redirect('home')


# ── Home ───────────────────────────────────────────────────────
def home(request):
    gender = request.session.get('gender')

    if gender == 'women':
        items = Product.objects.filter(gender='women', in_stock=True)
        return render(request, 'store/home_women.html', {'items': items})

    elif gender == 'men':
        items = Product.objects.filter(gender='men', in_stock=True)
        return render(request, 'store/home_men.html', {'items': items})

    return redirect('gender_select')


# ── Shop ───────────────────────────────────────────────────────
def shop(request):
    gender = request.session.get('gender')
    if gender not in ('women', 'men'):
        return redirect('gender_select')

    tags = [
        "all",
        "Traditional",
        "Modern",
        "Ceremony",
        "Classic",
        "Winter",
        "Accessory"
    ]

    q = (request.GET.get('q') or '').strip()
    tag = (request.GET.get('tag') or '').strip()

    items = Product.objects.filter(gender=gender, in_stock=True)

    if q:
        items = items.filter(name__icontains=q) | items.filter(tag__icontains=q)

    if tag and tag != 'all':
        items = items.filter(tag=tag)

    return render(request, 'store/shop.html', {
        'items': items,
        'tags': tags,
        'active_tag': tag,
        'q': q,
        'gender': gender
    })


# ── Cart helpers ───────────────────────────────────────────────
def _normalize_size(size):
    return (size or 'M').strip().upper()


def _line_key(pid, size):
    return f'{pid}__{size}'


def _parse_line_key(key):
    parts = str(key).split('__', 1)
    if len(parts) != 2:
        return None, None
    return parts[0], parts[1]


def _get_session_cart(request):
    cart = request.session.get('cart', {})
    clean = {}
    for key, value in cart.items():
        pid, size = _parse_line_key(key)
        if pid and size and str(value).isdigit() and int(value) > 0:
            clean[_line_key(pid, _normalize_size(size))] = int(value)
    return clean


def _cart_lines_db(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    return [
        {
            'product': ci.product,
            'size': ci.size,
            'qty': ci.quantity,
            'line_total': ci.line_total(),
            'key': ci.line_key,
        }
        for ci in items
    ]


def _cart_lines_session(request):
    cart = _get_session_cart(request)
    lines = []

    for key, qty in cart.items():
        pid, size = _parse_line_key(key)
        try:
            p = Product.objects.get(product_id=pid)
            if not p.has_size(size):
                continue
            lines.append({
                'product': p,
                'size': size,
                'qty': qty,
                'line_total': p.price * qty,
                'key': key,
            })
        except Product.DoesNotExist:
            pass

    return lines


# ── Cart ───────────────────────────────────────────────────────
def cart_view(request):
    if request.user.is_authenticated:
        lines = _cart_lines_db(request)
    else:
        lines = _cart_lines_session(request)

    total = sum(line['line_total'] for line in lines)

    return render(request, 'store/cart.html', {
        'lines': lines,
        'total': total
    })


def cart_add(request, pid):
    if request.method != 'POST':
        return redirect('shop')

    product = get_object_or_404(Product, product_id=pid)
    size = _normalize_size(request.POST.get('size'))

    if not product.has_size(size):
        messages.error(request, 'Please choose an available size.')
        return redirect(request.POST.get('next') or 'shop')

    if request.user.is_authenticated:
        ci, created = CartItem.objects.get_or_create(
            user=request.user,
            product=product,
            size=size,
            defaults={'quantity': 1}
        )
        if not created:
            ci.quantity += 1
            ci.save()
    else:
        cart = _get_session_cart(request)
        key = _line_key(pid, size)
        cart[key] = cart.get(key, 0) + 1
        request.session['cart'] = cart

    messages.success(request, f'Added: {product.name} / Size {size}')
    return redirect(request.POST.get('next') or 'cart')


def cart_remove(request, pid):
    if request.method == 'POST':
        size = _normalize_size(request.POST.get('size'))

        if request.user.is_authenticated:
            CartItem.objects.filter(
                user=request.user,
                product__product_id=pid,
                size=size
            ).delete()
        else:
            cart = _get_session_cart(request)
            cart.pop(_line_key(pid, size), None)
            request.session['cart'] = cart

        messages.info(request, 'Item removed from cart.')

    return redirect('cart')


def cart_update(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            for ci in CartItem.objects.filter(user=request.user):
                val = request.POST.get(f'qty_{ci.line_key}', '0')
                try:
                    qty = int(val)
                except ValueError:
                    qty = 0

                if qty <= 0:
                    ci.delete()
                else:
                    ci.quantity = min(qty, 99)
                    ci.save()
        else:
            cart = _get_session_cart(request)

            for key in list(cart.keys()):
                val = request.POST.get(f'qty_{key}', '0')
                try:
                    qty = int(val)
                except ValueError:
                    qty = 0

                if qty <= 0:
                    cart.pop(key, None)
                else:
                    cart[key] = min(qty, 99)

            request.session['cart'] = cart

        messages.success(request, 'Cart updated.')

    return redirect('cart')


# ── Checkout ───────────────────────────────────────────────────
@login_required
def checkout(request):
    lines = _cart_lines_db(request)

    if not lines:
        messages.info(request, 'Your cart is empty.')
        return redirect('shop')

    total = sum(line['line_total'] for line in lines)

    order = Order.objects.create(user=request.user, total_price=total)

    for line in lines:
        OrderItem.objects.create(
            order=order,
            product=line['product'],
            size=line['size'],
            quantity=line['qty'],
            price=line['product'].price
        )

    CartItem.objects.filter(user=request.user).delete()

    messages.success(request, f'Order #{order.pk} placed successfully!')
    return redirect('checkout_success')


def checkout_success(request):
    return render(request, 'store/success.html')



# ── Quiz ───────────────────────────────────────────────────────
def quiz(request):
    return render(request, 'store/quiz.html')
