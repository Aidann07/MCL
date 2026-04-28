from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True
    dependencies = [
        ('accounts', '0001_initial'),
    ]
    operations = [
        migrations.CreateModel(
            name='Product',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('product_id', models.CharField(max_length=10, unique=True)),
                ('name', models.CharField(max_length=200)),
                ('price', models.PositiveIntegerField()),
                ('gender', models.CharField(choices=[('women', 'Women'), ('men', 'Men')], max_length=10)),
                ('tag', models.CharField(choices=[('Traditional','Traditional'),('Modern','Modern'),('Ceremony','Ceremony'),('Festive','Festive'),('Classic','Classic'),('Accessory','Accessory'),('Winter','Winter')], max_length=20)),
                ('img', models.CharField(max_length=200)),
                ('description', models.TextField(blank=True, default='')),
                ('in_stock', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ['gender', 'price'], 'verbose_name': 'Product'},
        ),
        migrations.CreateModel(
            name='Order',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('total_price', models.PositiveIntegerField()),
                ('status', models.CharField(choices=[('pending','Pending'),('confirmed','Confirmed'),('shipped','Shipped'),('delivered','Delivered')], default='pending', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='orders', to='accounts.customuser')),
            ],
            options={'ordering': ['-created_at'], 'verbose_name': 'Order'},
        ),
        migrations.CreateModel(
            name='OrderItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('quantity', models.PositiveIntegerField()),
                ('price', models.PositiveIntegerField()),
                ('order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='store.order')),
                ('product', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to='store.product')),
            ],
        ),
        migrations.CreateModel(
            name='CartItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
                ('quantity', models.PositiveIntegerField(default=1)),
                ('added_at', models.DateTimeField(auto_now_add=True)),
                ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='store.product')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='cart_items', to='accounts.customuser')),
            ],
            options={'unique_together': {('user', 'product')}},
        ),
    ]
