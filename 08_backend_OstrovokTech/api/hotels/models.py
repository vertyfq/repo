"""Мета-отели и отели поставщиков."""
from django.db import models


class MetaHotel(models.Model):
    """Мета-отель (объединение отелей поставщиков)."""

    name = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name = "Мета-отель"
        verbose_name_plural = "Мета-отели"

    def __str__(self):
        return self.name or f"MetaHotel #{self.id}"


class SupplierHotel(models.Model):
    """Отель поставщика."""

    name = models.CharField(max_length=255)
    supplier_id = models.CharField(max_length=64)
    meta_hotel = models.ForeignKey(
        MetaHotel,
        on_delete=models.PROTECT,
        related_name="hotels",
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Отель поставщика"
        verbose_name_plural = "Отели поставщиков"

    def __str__(self):
        return f"{self.name} ({self.supplier_id})"


class HotelHistory(models.Model):
    """История привязки отеля к мета-отелю."""

    hotel = models.ForeignKey(SupplierHotel, on_delete=models.CASCADE, related_name="history")
    meta_hotel = models.ForeignKey(MetaHotel, on_delete=models.CASCADE, related_name="+")
    attached_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-attached_at"]
        verbose_name = "История привязки"
        verbose_name_plural = "История привязок"
