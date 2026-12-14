from django.db import models
from django.utils import timezone

class Class(models.Model):
    CLASS_TYPE_CHOICES = [("Yoga", "Yoga"), ("Gym", "Gym"), ("Dance", "Dance")]
    class_type = models.CharField(max_length=10, choices=CLASS_TYPE_CHOICES)
    date = models.DateTimeField()
    capacity = models.PositiveIntegerField()
    booked_slots = models.PositiveIntegerField(default=0)
    waiting_list = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"{self.class_type} — {timezone.localtime(self.date):%d %b %Y, %I:%M %p}"

class Booking(models.Model):
    name = models.CharField(max_length=100)
    user_id = models.CharField(max_length=100, unique=True)
    class_instance = models.ForeignKey(Class, on_delete=models.CASCADE, related_name="bookings")
    booked_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Booking #{self.pk} — {self.name}"
