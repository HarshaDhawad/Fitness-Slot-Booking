from datetime import date as date_type, timedelta
from uuid import uuid4
from django.db import transaction
from django.utils import timezone
from rest_framework import status, views
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from .models import Booking, Class
from .serializers import BookingSerializer, ClassSerializer

class ClassPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100

class ClassListView(views.APIView):
    def get(self, request):
        queryset = Class.objects.all().order_by("date")
        class_type = request.query_params.get("class_type")
        class_date = request.query_params.get("date")
        if class_type:
            if class_type not in {item[0] for item in Class.CLASS_TYPE_CHOICES}:
                return Response({"error": "class_type must be Yoga, Gym or Dance."}, status=400)
            queryset = queryset.filter(class_type=class_type)
        if class_date:
            try:
                date_type.fromisoformat(class_date)
            except ValueError:
                return Response({"error": "date must use YYYY-MM-DD format."}, status=400)
            queryset = queryset.filter(date__date=class_date)
        paginator = ClassPagination()
        page = paginator.paginate_queryset(queryset, request, view=self)
        return paginator.get_paginated_response(ClassSerializer(page, many=True).data)

class BookClassView(views.APIView):
    def post(self, request):
        name = str(request.data.get("name", "")).strip()
        try:
            class_id = int(request.data.get("class_id"))
        except (TypeError, ValueError):
            return Response({"error": "A valid class_id is required."}, status=400)
        if not name or len(name) > 100:
            return Response({"error": "Name is required and must be 100 characters or fewer."}, status=400)
        with transaction.atomic():
            try:
                session = Class.objects.select_for_update().get(pk=class_id)
            except Class.DoesNotExist:
                return Response({"error": "Class not found."}, status=404)
            if session.date <= timezone.now():
                return Response({"error": "This class has already started or finished."}, status=400)
            booked = Booking.objects.filter(class_instance=session).count()
            waiting = list(session.waiting_list or [])
            user_id = uuid4().hex
            if booked < session.capacity and not waiting:
                booking = Booking.objects.create(name=name, user_id=user_id, class_instance=session)
                session.booked_slots = booked + 1
                session.save(update_fields=["booked_slots"])
                return Response({"message": "Booking confirmed.", "booking_id": booking.pk, "user_id": user_id}, status=201)
            waiting.append({"user_id": user_id, "name": name})
            session.waiting_list = waiting
            session.booked_slots = booked
            session.save(update_fields=["waiting_list", "booked_slots"])
            return Response({"message": "Class is full. You have been added to the waitlist.", "waitlist_position": len(waiting), "user_id": user_id}, status=202)

class CancelBookingView(views.APIView):
    def post(self, request):
        try:
            booking_id = int(request.data.get("booking_id"))
        except (TypeError, ValueError):
            return Response({"error": "A valid booking_id is required."}, status=400)
        with transaction.atomic():
            try:
                booking = Booking.objects.select_for_update().get(pk=booking_id)
            except Booking.DoesNotExist:
                return Response({"error": "Booking not found."}, status=404)
            session = Class.objects.select_for_update().get(pk=booking.class_instance_id)
            if session.date <= timezone.now() + timedelta(minutes=30):
                return Response({"error": "Bookings cannot be cancelled within 30 minutes of class start."}, status=400)
            booking.delete()
            waiting = list(session.waiting_list or [])
            promoted = False
            if waiting:
                person = waiting.pop(0)
                if isinstance(person, dict):
                    next_id, next_name = str(person.get("user_id") or uuid4().hex), str(person.get("name") or "Waitlisted member")
                else:
                    next_id, next_name = str(person), "Waitlisted member"
                Booking.objects.create(name=next_name[:100], user_id=next_id, class_instance=session)
                promoted = True
            session.waiting_list = waiting
            session.booked_slots = Booking.objects.filter(class_instance=session).count()
            session.save(update_fields=["waiting_list", "booked_slots"])
        message = "Booking cancelled and the next waitlisted person was promoted." if promoted else "Booking cancelled."
        return Response({"message": message, "waitlist_promoted": promoted}, status=200)

class BookingDetailsView(views.APIView):
    def get(self, request):
        queryset = Booking.objects.select_related("class_instance").all().order_by("-booked_at")
        class_id, class_date = request.query_params.get("class_id"), request.query_params.get("date")
        if class_id:
            try:
                class_id = int(class_id)
            except ValueError:
                return Response({"error": "class_id must be an integer."}, status=400)
            queryset = queryset.filter(class_instance_id=class_id)
        if class_date:
            try:
                date_type.fromisoformat(class_date)
            except ValueError:
                return Response({"error": "date must use YYYY-MM-DD format."}, status=400)
            queryset = queryset.filter(class_instance__date__date=class_date)
        return Response(BookingSerializer(queryset, many=True).data)
