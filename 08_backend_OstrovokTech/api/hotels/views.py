"""REST API: отели, мета-отели, объединение, история."""
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from hotels.models import HotelHistory, MetaHotel, SupplierHotel
from hotels.serializers import (
    HotelHistorySerializer,
    MetaHotelSerializer,
    SupplierHotelSerializer,
)


class SupplierHotelViewSet(ModelViewSet):
    queryset = SupplierHotel.objects.all()
    serializer_class = SupplierHotelSerializer

    def perform_update(self, serializer):
        hotel = self.get_object()
        old_meta = hotel.meta_hotel_id
        new_meta = serializer.validated_data.get("meta_hotel")
        if new_meta is not None and new_meta.id != old_meta:
            HotelHistory.objects.create(hotel=hotel, meta_hotel=new_meta)
        serializer.save()

    @action(detail=True, methods=["get"], url_path="history")
    def history(self, request, pk=None):
        hotel = self.get_object()
        qs = HotelHistory.objects.filter(hotel=hotel)
        ser = HotelHistorySerializer(qs, many=True)
        return Response(ser.data)


class MetaHotelViewSet(ModelViewSet):
    queryset = MetaHotel.objects.prefetch_related("hotels")
    serializer_class = MetaHotelSerializer

    @action(detail=False, methods=["post"], url_path="merge")
    def merge(self, request):
        """Создать мета-отель и привязать отели. Body: { "hotel_ids": [1, 2, 3] }."""
        hotel_ids = request.data.get("hotel_ids", [])
        if not hotel_ids:
            return Response(
                {"error": "hotel_ids required"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        hotels = list(SupplierHotel.objects.filter(id__in=hotel_ids))
        if len(hotels) != len(hotel_ids):
            return Response(
                {"error": "some hotel ids not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        meta = MetaHotel.objects.create()
        for hotel in hotels:
            HotelHistory.objects.create(hotel=hotel, meta_hotel=meta)
            hotel.meta_hotel = meta
            hotel.save()
        ser = MetaHotelSerializer(meta)
        return Response(ser.data, status=status.HTTP_201_CREATED)
