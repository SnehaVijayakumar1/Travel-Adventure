from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views
from bookings import views as booking_views

urlpatterns = [
    # The familiar /admin/ entry opens the travel booking totals and manager.
    path("admin/", booking_views.admin_booking_list, name="admin_booking_dashboard"),
    # Keep Django's built-in model administration available on its own route.
    path("django-admin/", admin.site.urls),

    # Public landing page and original account flow
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("user/", views.user_view, name="user"),
    path("profile/", views.profile_view, name="profile"),
    path("logout/", views.logout_view, name="logout"),

    # Booking CRUD and staff booking center
    path("bookings/", include("bookings.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
