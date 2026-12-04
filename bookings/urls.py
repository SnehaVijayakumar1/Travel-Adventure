from django.urls import path
from . import views

urlpatterns = [
    path("", views.booking_list, name="booking_list"),
    path("new/", views.booking_create, name="booking_create"),
    path("<int:pk>/edit/", views.booking_update, name="booking_update"),
    path("<int:pk>/delete/", views.booking_delete, name="booking_delete"),
    path("admin-center/", views.admin_booking_list, name="admin_booking_list"),
    path("admin-center/new/", views.admin_booking_create, name="admin_booking_create"),
    path("admin-center/<int:pk>/edit/", views.admin_booking_update, name="admin_booking_update"),
    path("admin-center/<int:pk>/delete/", views.admin_booking_delete, name="admin_booking_delete"),
]
