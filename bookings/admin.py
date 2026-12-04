
from django.contrib import admin
from .models import TravelBooking


@admin.register(TravelBooking)
class TravelBookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "package",
        "destination",
        "travel_date",
        "travelers",
        "status",
        "created_at",
    )
    list_filter = ("status", "package", "travel_date", "created_at")
    search_fields = (
        "customer__username",
        "customer__email",
        "destination",
        "contact_phone",
    )
    list_editable = ("status",)
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "travel_date"
    ordering = ("-created_at",)

from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "updated_at")
    search_fields = ("user__username", "user__email")
    readonly_fields = ("updated_at",)
