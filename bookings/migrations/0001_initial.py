# Generated for TravelBooking CRUD support.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name="TravelBooking",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("package", models.CharField(choices=[("Mountain Adventure", "Mountain Adventure — 5 Days / 4 Nights"), ("Beach Holiday", "Beach Holiday — 4 Days / 3 Nights"), ("Wildlife Safari", "Wildlife Safari — 3 Days / 2 Nights"), ("Tropical Bali Getaway", "Tropical Bali Getaway"), ("Custom Trip", "Custom Trip")], max_length=80)),
                ("destination", models.CharField(max_length=120)),
                ("travel_date", models.DateField()),
                ("travelers", models.PositiveSmallIntegerField(default=1)),
                ("contact_phone", models.CharField(blank=True, max_length=30)),
                ("special_requests", models.TextField(blank=True)),
                ("status", models.CharField(choices=[("pending", "Pending review"), ("confirmed", "Confirmed"), ("cancelled", "Cancelled")], default="pending", max_length=12)),
                ("admin_notes", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("customer", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="travel_bookings", to=settings.AUTH_USER_MODEL)),
            ],
            options={"verbose_name": "Travel booking", "verbose_name_plural": "Travel bookings", "ordering": ["-created_at"]},
        ),
    ]
