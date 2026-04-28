from .models import CartItem


def globals(request):
    cart_count = 0
    if request.user.is_authenticated:
        cart_count = CartItem.objects.filter(user=request.user).values_list(
            'quantity', flat=True
        )
        cart_count = sum(cart_count)
    else:
        cart = request.session.get('cart', {})
        cart_count = sum(int(v) for v in cart.values() if str(v).isdigit())

    gender = request.session.get('gender', '')
    return {'cart_count': cart_count, 'gender': gender}
