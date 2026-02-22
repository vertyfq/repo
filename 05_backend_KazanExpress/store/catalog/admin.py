"""Админка: магазины, товары, категории."""
from django.contrib import admin
from django.utils.html import format_html

from catalog.models import Category, Product, Shop


@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    """Админ магазинов: поиск по названию, изображение."""

    list_display = ("id", "title", "image_preview")
    search_fields = ("title",)
    readonly_fields = ("id", "image_preview")

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="80" height="80" />', obj.image.url)
        return "-"

    image_preview.short_description = "Изображение"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Админ товаров: поиск, сортировка, фильтры, первое изображение как главное."""

    list_display = ("id", "title", "shop", "price", "orders_count", "active", "image_preview")
    list_filter = ("active", "shop")
    search_fields = ("id", "title")
    list_editable = ("active",)
    filter_horizontal = ("categories",)
    readonly_fields = ("id", "image_preview")

    def get_ordering(self, request):
        return ["-orders_count", "price"]

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="80" height="80" />', obj.image.url)
        return "-"

    image_preview.short_description = "Главное изображение"


def category_paths(category: Category) -> list[str]:
    """Все пути от корней до категории (рекурсия по родителям)."""
    if not category.parents.exists():
        return [[category.title]]
    paths = []
    for parent in category.parents.all():
        for path in category_paths(parent):
            paths.append(path + [category.title])
    return paths if paths else [[category.title]]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админ категорий: поиск, родители, отображение путей."""

    list_display = ("id", "title", "paths_display")
    search_fields = ("title", "products__id", "parents__title")
    filter_horizontal = ("parents",)
    readonly_fields = ("id", "paths_display")

    def paths_display(self, obj):
        paths = category_paths(obj)
        return " | ".join(" / ".join(p) for p in paths[:5])

    paths_display.short_description = "Пути к категории"
