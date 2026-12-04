from django.conf import settings
from django.db import models
from django.core.validators import FileExtensionValidator
from .image_validation import validate_profile_photo


class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    photo = models.FileField(upload_to="profile_photos/", blank=True, validators=[FileExtensionValidator(["jpg", "jpeg", "png"]), validate_profile_photo])
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile for {self.user.username}"


class TravelBooking(models.Model):
    STATUS_CHOICES = [("pending", "Pending review"), ("confirmed", "Confirmed"), ("cancelled", "Cancelled")]
    PACKAGE_CHOICES = [
        ("Mountain Adventure", "Mountain Adventure — 5 Days / 4 Nights"),
        ("Beach Holiday", "Beach Holiday — 4 Days / 3 Nights"),
        ("Wildlife Safari", "Wildlife Safari — 3 Days / 2 Nights"),
        ("Tropical Bali Getaway", "Tropical Bali Getaway"),
        ("Custom Trip", "Custom Trip"),
    ]
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="travel_bookings")
    package = models.CharField(max_length=80, choices=PACKAGE_CHOICES)
    destination = models.CharField(max_length=120)
    travel_date = models.DateField()
    travelers = models.PositiveSmallIntegerField(default=1)
    contact_phone = models.CharField(max_length=30, blank=True)
    special_requests = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    admin_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Travel booking"
        verbose_name_plural = "Travel bookings"

    def __str__(self):
        return f"Booking #{self.pk} — {self.customer.username} — {self.package}"
