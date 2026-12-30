from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from maxhrms_api.api_methods.base.pagination import MaxhrmsPageNumberPagination

from ...api_serializers.notifications.serializers import NotificationSerializer

# Create your views here.


class NotificationView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, type):
        if type == "all":
            # SOFT_DELETE keeps deleted rows in the table; the manager's
            # all() does not filter them, so exclude them explicitly or the
            # mobile inbox keeps showing notifications the user deleted.
            queryset = request.user.notifications.filter(deleted=False)
        elif type == "unread":
            queryset = request.user.notifications.unread()
        else:
            return Response(
                {"detail": "Unknown notification type."}, status=404
            )

        pagination = MaxhrmsPageNumberPagination()
        page = pagination.paginate_queryset(queryset, request)
        serializer = NotificationSerializer(page, many=True)
        return pagination.get_paginated_response(serializer.data)


class NotificationReadDelView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, id):
        obj = request.user.notifications.filter(id=id, deleted=False).first()
        if obj is None:
            return Response({"detail": "Not found."}, status=404)
        obj.mark_as_read()
        serializer = NotificationSerializer(obj)
        return Response(serializer.data, status=200)

    def delete(self, request, id):
        obj = request.user.notifications.filter(id=id, deleted=False).first()
        if obj is None:
            return Response({"detail": "Not found."}, status=404)
        obj.deleted = True
        obj.save()
        return Response({"status": "deleted"}, status=200)


class NotificationBulkReadDelView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        obj = request.user.notifications.all()
        obj.mark_all_as_read()
        return Response({"status": "marked as read"}, status=200)

    def delete(self, request):
        obj = request.user.notifications.all()
        obj.mark_all_as_deleted()
        return Response({"status": "deleted"}, status=200)


class NotificationBulkDelUnreadMessageView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        obj = request.user.notifications.unread()
        obj.mark_all_as_deleted()
        return Response({"status": "deleted"}, status=200)
