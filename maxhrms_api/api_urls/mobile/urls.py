from django.urls import path

from ...api_views.mobile.devices import DeviceTokenView
from ...api_views.mobile.views import MobileHomeAPIView, MobileTeamAPIView

urlpatterns = [
    path("home/", MobileHomeAPIView.as_view(), name="api-mobile-home"),
    path("team/", MobileTeamAPIView.as_view(), name="api-mobile-team"),
    path("devices/", DeviceTokenView.as_view(), name="api-mobile-devices"),
]
