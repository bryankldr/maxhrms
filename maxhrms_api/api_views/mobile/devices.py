"""
Device-token registration for FCM push.

The mobile app calls this after sign-in (and whenever FCM rotates the
token) so the backend knows which devices belong to which user. Unregister
is best-effort: a dead token is also pruned automatically when FCM reports
it as UNREGISTERED, so a missed DELETE only delays cleanup, never leaks.
"""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from notifications.models import DeviceToken


class DeviceTokenView(APIView):
    def post(self, request):
        token = str(request.data.get("token") or "").strip()
        if not token:
            return Response(
                {"detail": "token is required."}, status=status.HTTP_400_BAD_REQUEST
            )

        platform = str(request.data.get("platform") or "android")[:20]
        device_name = str(request.data.get("device_name") or "")[:255]

        # update_or_create on the unique token reassigns the row when a
        # different user signs in on the same physical device.
        DeviceToken.objects.update_or_create(
            token=token,
            defaults={
                "user": request.user,
                "platform": platform,
                "device_name": device_name,
                "is_active": True,
            },
        )
        return Response({"registered": True}, status=status.HTTP_201_CREATED)

    def delete(self, request):
        token = str(request.data.get("token") or "").strip()
        if token:
            DeviceToken.objects.filter(user=request.user, token=token).update(
                is_active=False
            )
        return Response({"registered": False}, status=status.HTTP_200_OK)
