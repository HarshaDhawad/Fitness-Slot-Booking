from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Class", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("class_type", models.CharField(choices=[("Yoga", "Yoga"), ("Gym", "Gym"), ("Dance", "Dance")], max_length=10)), ("date", models.DateTimeField()), ("capacity", models.PositiveIntegerField()), ("booked_slots", models.PositiveIntegerField(default=0)), ("waiting_list", models.JSONField(blank=True, default=list))]),
        migrations.CreateModel(name="Booking", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("name", models.CharField(max_length=100)), ("user_id", models.CharField(max_length=100, unique=True)), ("booked_at", models.DateTimeField(default=django.utils.timezone.now)), ("class_instance", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="bookings", to="classes.class"))]),
    ]
