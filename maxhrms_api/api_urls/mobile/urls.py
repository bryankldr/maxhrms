from django.urls import path

from ...api_views.mobile.devices import DeviceTokenView
from ...api_views.mobile.views import MobileHomeAPIView

urlpatterns = [
    path("home/", MobileHomeAPIView.as_view(), name="api-mobile-home"),
    path("devices/", DeviceTokenView.as_view(), name="api-mobile-devices"),
]
