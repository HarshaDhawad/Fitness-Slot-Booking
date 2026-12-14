from rest_framework import serializers
from .models import Booking, Class

class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = Class
        fields = ("id", "class_type", "date", "capacity", "booked_slots", "waiting_list")

class BookingSerializer(serializers.ModelSerializer):
    class_type = serializers.CharField(source="class_instance.class_type", read_only=True)
    class_date = serializers.DateTimeField(source="class_instance.date", read_only=True)
    class Meta:
        model = Booking
        fields = ("id", "name", "user_id", "class_instance", "class_type", "class_date", "booked_at")
