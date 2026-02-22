from django.urls import path, include
from rest_framework.routers import DefaultRouter

from hotels.views import MetaHotelViewSet, SupplierHotelViewSet

router = DefaultRouter()
router.register("hotels", SupplierHotelViewSet, basename="hotel")
router.register("meta-hotels", MetaHotelViewSet, basename="meta-hotel")

urlpatterns = [
    path("", include(router.urls)),
]
