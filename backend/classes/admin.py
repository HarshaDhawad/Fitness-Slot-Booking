from django.contrib import admin
from .models import Booking, Class

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ("id", "class_type", "date", "capacity", "booked_slots")
    list_filter = ("class_type", "date")
    ordering = ("date",)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "user_id", "class_instance", "booked_at")
    search_fields = ("name", "user_id")
    readonly_fields = ("user_id", "booked_at")
