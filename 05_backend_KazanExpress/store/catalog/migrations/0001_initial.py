# Generated manually for catalog app

from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name="Shop",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=255, verbose_name="Название")),
                ("image", models.ImageField(blank=True, null=True, upload_to="shops/", verbose_name="Изображение")),
            ],
            options={
                "verbose_name": "Магазин",
                "verbose_name_plural": "Магазины",
            },
        ),
        migrations.CreateModel(
            name="Category",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=255, verbose_name="Название")),
                ("image", models.ImageField(blank=True, null=True, upload_to="categories/", verbose_name="Изображение")),
            ],
            options={
                "verbose_name": "Категория",
                "verbose_name_plural": "Категории",
            },
        ),
        migrations.AddField(
            model_name="category",
            name="parents",
            field=models.ManyToManyField(blank=True, related_name="children", to="catalog.category", verbose_name="Родительские категории"),
        ),
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=255, verbose_name="Название")),
                ("price", models.DecimalField(decimal_places=2, max_digits=12, verbose_name="Цена")),
                ("active", models.BooleanField(default=True, verbose_name="Активен")),
                ("orders_count", models.PositiveIntegerField(default=0, verbose_name="Количество заказов")),
                ("image", models.ImageField(blank=True, null=True, upload_to="products/", verbose_name="Изображение")),
                ("shop", models.ForeignKey(on_delete=models.CASCADE, related_name="products", to="catalog.shop", verbose_name="Магазин")),
                ("categories", models.ManyToManyField(blank=True, related_name="products", to="catalog.category", verbose_name="Категории")),
            ],
            options={
                "verbose_name": "Товар",
                "verbose_name_plural": "Товары",
                "ordering": ["-orders_count", "price"],
            },
        ),
    ]
