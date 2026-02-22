# Generated manually for hotels app

from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="MetaHotel",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(blank=True, max_length=255)),
            ],
            options={
                "verbose_name": "Мета-отель",
                "verbose_name_plural": "Мета-отели",
            },
        ),
        migrations.CreateModel(
            name="SupplierHotel",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=255)),
                ("supplier_id", models.CharField(max_length=64)),
                ("meta_hotel", models.ForeignKey(blank=True, null=True, on_delete=models.PROTECT, related_name="hotels", to="hotels.metahotel")),
            ],
            options={
                "verbose_name": "Отель поставщика",
                "verbose_name_plural": "Отели поставщиков",
            },
        ),
        migrations.CreateModel(
            name="HotelHistory",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("attached_at", models.DateTimeField(auto_now_add=True)),
                ("hotel", models.ForeignKey(on_delete=models.CASCADE, related_name="history", to="hotels.supplierhotel")),
                ("meta_hotel", models.ForeignKey(on_delete=models.CASCADE, related_name="+", to="hotels.metahotel")),
            ],
            options={
                "verbose_name": "История привязки",
                "verbose_name_plural": "История привязок",
                "ordering": ["-attached_at"],
            },
        ),
    ]
