from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("store", "0002_alter_cartitem_options_alter_product_options_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="product",
            name="available_sizes",
            field=models.CharField(
                default="XS,S,M,L,XL",
                help_text="Comma-separated sizes, e.g. XS,S,M,L,XL",
                max_length=50,
            ),
        ),
        migrations.AddField(
            model_name="cartitem",
            name="size",
            field=models.CharField(
                choices=[
                    ("XS", "XS"),
                    ("S", "S"),
                    ("M", "M"),
                    ("L", "L"),
                    ("XL", "XL"),
                    ("XXL", "XXL"),
                ],
                default="M",
                max_length=5,
            ),
        ),
        migrations.AddField(
            model_name="orderitem",
            name="size",
            field=models.CharField(
                choices=[
                    ("XS", "XS"),
                    ("S", "S"),
                    ("M", "M"),
                    ("L", "L"),
                    ("XL", "XL"),
                    ("XXL", "XXL"),
                ],
                default="M",
                max_length=5,
            ),
        ),
        migrations.AlterUniqueTogether(
            name="cartitem",
            unique_together={("user", "product", "size")},
        ),
    ]
