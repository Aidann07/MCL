from django.core.management.base import BaseCommand
from store.models import Product


PRODUCTS = [
    # Women
    {'product_id': 'w1', 'name': 'Silk Trim Deel', 'price': 120, 'gender': 'women', 'tag': 'Traditional', 'img': 'img/r3.jpg', 'description': 'Elegant deel crafted from natural silk with intricate trim details.'},
    {'product_id': 'w2', 'name': 'Velvet Night Deel', 'price': 129, 'gender': 'women', 'tag': 'Modern', 'img': 'img/uka2.jpg', 'description': 'A modern twist on the classic deel using premium velvet fabric.'},
    {'product_id': 'w3', 'name': 'Royal Collar Deel', 'price': 139, 'gender': 'women', 'tag': 'Ceremony', 'img': 'img/r1.jpg', 'description': 'Ceremonial deel with ornate collar, worn at formal occasions.'},
    {'product_id': 'w4', 'name': 'Modern Dress Deel', 'price': 110, 'gender': 'women', 'tag': 'Modern', 'img': 'img/b3.jpg', 'description': 'Contemporary silhouette blending nomadic heritage with modern fashion.'},
    {'product_id': 'w5', 'name': 'Classic Black Deel', 'price': 125, 'gender': 'women', 'tag': 'Classic', 'img': 'img/f1.jpg', 'description': 'Timeless black deel, a wardrobe staple for every occasion.'},
    {'product_id': 'w6', 'name': 'Golden Luxury Deel', 'price': 150, 'gender': 'women', 'tag': 'Ceremony', 'img': 'img/c3.jpg', 'description': 'Lavish silk and gold thread deel for the most prestigious events.'},
    # Men
    {'product_id': 'm1', 'name': 'Sky Blue Deel', 'price': 115, 'gender': 'men', 'tag': 'Traditional', 'img': 'img/a1_men.jpg', 'description': 'Traditional sky blue deel representing the vast Mongolian steppe.'},
    {'product_id': 'm2', 'name': 'Dark Wool Deel', 'price': 130, 'gender': 'men', 'tag': 'Traditional', 'img': 'img/men.jpg', 'description': 'Heavy wool deel for enduring the harsh nomadic winters.'},
    {'product_id': 'm3', 'name': 'Golden Trim Deel', 'price': 140, 'gender': 'men', 'tag': 'Ceremony', 'img': 'img/b1_men.jpg', 'description': 'Ceremonial deel adorned with golden embroidery and trim.'},
    {'product_id': 'm4', 'name': 'Modern Men\'s Deel', 'price': 108, 'gender': 'men', 'tag': 'Modern', 'img': 'img/c1_men.jpg', 'description': 'Sleek modern cut for the contemporary Mongolian gentleman.'},
    {'product_id': 'm5', 'name': 'Classic Belt Set', 'price': 95, 'gender': 'men', 'tag': 'Accessory', 'img': 'img/c3_men.jpg', 'description': 'Premium leather belt set, the perfect complement to any deel.'},
    {'product_id': 'm6', 'name': 'Winter Warrior Deel', 'price': 160, 'gender': 'men', 'tag': 'Winter', 'img': 'img/d1_men.jpg', 'description': 'Extra thick wool deel crafted for the coldest Mongolian winters.'},
]


class Command(BaseCommand):
    help = 'Seed the database with initial products'

    def handle(self, *args, **kwargs):
        created = 0
        for data in PRODUCTS:
            _, made = Product.objects.get_or_create(
                product_id=data['product_id'],
                defaults=data
            )
            if made:
                created += 1
        self.stdout.write(self.style.SUCCESS(
            f'Done! {created} new products added. Total: {Product.objects.count()} products.'
        ))
