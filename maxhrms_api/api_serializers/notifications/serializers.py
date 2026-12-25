from rest_framework import serializers

from notifications.models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    # The stored verb is the English msgid; get_translated_verb() renders it
    # in the request's active locale (Indonesian by default), so the mobile
    # inbox shows the same wording the web UI does.
    verb = serializers.SerializerMethodField()

    class Meta:
        model = Notification
        fields = ["id", "level", "unread", "verb", "timestamp", "deleted", "data"]

    def get_verb(self, obj):
        return obj.get_translated_verb()
