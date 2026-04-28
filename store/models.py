from django.db import models


class Product(models.Model):
    GENDER_CHOICES = [('women', 'Women'), ('men', 'Men')]
    TAG_CHOICES = [
        ('Traditional', 'Traditional'),
        ('Modern', 'Modern'),
        ('Ceremony', 'Ceremony'),
        ('Festive', 'Festive'),
        ('Classic', 'Classic'),
        ('Accessory', 'Accessory'),
        ('Winter', 'Winter'),
    ]
    SIZE_CHOICES = [
        ('XS', 'XS'),
        ('S', 'S'),
        ('M', 'M'),
        ('L', 'L'),
        ('XL', 'XL'),
        ('XXL', 'XXL'),
    ]

    product_id = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    tag = models.CharField(max_length=20, choices=TAG_CHOICES)
    img = models.CharField(max_length=200, help_text='Relative path: img/filename.jpg')
    description = models.TextField(blank=True, default='')
    available_sizes = models.CharField(
        max_length=50,
        default='XS,S,M,L,XL',
        help_text='Comma-separated sizes, e.g. XS,S,M,L,XL'
    )
    in_stock = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['gender', 'price']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return f'{self.name} ({self.gender})'

    def get_sizes(self):
        allowed = {code for code, _ in self.SIZE_CHOICES}
        sizes = [size.strip().upper() for size in self.available_sizes.split(',') if size.strip()]
        sizes = [size for size in sizes if size in allowed]
        return sizes or ['M']

    def has_size(self, size):
        return size in self.get_sizes()


class CartItem(models.Model):
    """Persistent cart for logged-in users"""
    user = models.ForeignKey(
        'accounts.CustomUser',
        on_delete=models.CASCADE,
        related_name='cart_items'
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    size = models.CharField(max_length=5, choices=Product.SIZE_CHOICES, default='M')
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product', 'size')
        verbose_name = 'Cart Item'

    def __str__(self):
        return f'{self.user.username} — {self.product.name} ({self.size}) x{self.quantity}'

    def line_total(self):
        return self.product.price * self.quantity

    @property
    def line_key(self):
        return f'{self.product.product_id}__{self.size}'


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
    ]
    user = models.ForeignKey(
        'accounts.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        related_name='orders'
    )
    total_price = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Order'

    def __str__(self):
        return f'Order #{self.pk} by {self.user}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    size = models.CharField(max_length=5, choices=Product.SIZE_CHOICES, default='M')
    quantity = models.PositiveIntegerField()
    price = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.product} ({self.size}) x{self.quantity}'
