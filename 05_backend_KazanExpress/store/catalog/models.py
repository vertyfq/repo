"""Модели магазина, товара и категории."""
from django.db import models


class Shop(models.Model):
    """Магазин."""

    title = models.CharField("Название", max_length=255)
    image = models.ImageField("Изображение", upload_to="shops/", blank=True, null=True)

    class Meta:
        verbose_name = "Магазин"
        verbose_name_plural = "Магазины"

    def __str__(self) -> str:
        return self.title


class Category(models.Model):
    """Категория (иерархия через M2M к родителям)."""

    title = models.CharField("Название", max_length=255)
    parents = models.ManyToManyField(
        "self",
        symmetrical=False,
        blank=True,
        related_name="children",
        verbose_name="Родительские категории",
    )
    image = models.ImageField("Изображение", upload_to="categories/", blank=True, null=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self) -> str:
        return self.title


class Product(models.Model):
    """Товар."""

    shop = models.ForeignKey(
        Shop,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Магазин",
    )
    title = models.CharField("Название", max_length=255)
    price = models.DecimalField("Цена", max_digits=12, decimal_places=2)
    active = models.BooleanField("Активен", default=True)
    orders_count = models.PositiveIntegerField("Количество заказов", default=0)
    image = models.ImageField("Изображение", upload_to="products/", blank=True, null=True)
    categories = models.ManyToManyField(
        Category,
        related_name="products",
        blank=True,
        verbose_name="Категории",
    )

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ["-orders_count", "price"]

    def __str__(self) -> str:
        return self.title
