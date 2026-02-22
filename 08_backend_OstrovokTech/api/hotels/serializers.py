from rest_framework import serializers

from hotels.models import HotelHistory, MetaHotel, SupplierHotel


class SupplierHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierHotel
        fields = ("id", "name", "supplier_id", "meta_hotel")


class MetaHotelSerializer(serializers.ModelSerializer):
    hotels = SupplierHotelSerializer(many=True, read_only=True)

    class Meta:
        model = MetaHotel
        fields = ("id", "name", "hotels")


class HotelHistorySerializer(serializers.ModelSerializer):
    meta_hotel_id = serializers.IntegerField(source="meta_hotel_id", read_only=True)
    meta_hotel_name = serializers.CharField(source="meta_hotel.name", read_only=True)

    class Meta:
        model = HotelHistory
        fields = ("meta_hotel_id", "meta_hotel_name", "attached_at")
