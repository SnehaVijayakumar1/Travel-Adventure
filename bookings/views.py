
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator

from .models import TravelBooking
from .forms import TravelBookingForm


@login_required
def booking_list(request):
    records = TravelBooking.objects.filter(customer=request.user).order_by("-created_at")
    bookings = Paginator(records, 8).get_page(request.GET.get("page"))
    return render(request, "travel/booking_list.html", {
        "bookings": bookings,
        "booking_total": bookings.paginator.count,
    })


@login_required
def booking_create(request):
    if request.method == "POST":
        form = TravelBookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.save()

            messages.success(
                request,
                "Your adventure booking was created successfully!"
            )
            return redirect("booking_list")
    else:
        form = TravelBookingForm()

    return render(request, "travel/booking_form.html", {
        "form": form,
        "page_title": "Book Your Adventure",
        "button_text": "Confirm Booking",
    })


@login_required
def booking_update(request, pk):
    booking = get_object_or_404(
        TravelBooking,
        pk=pk,
        customer=request.user,
    )

    if request.method == "POST":
        form = TravelBookingForm(request.POST, instance=booking)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your booking was updated successfully!"
            )
            return redirect("booking_list")
    else:
        form = TravelBookingForm(instance=booking)

    return render(request, "travel/booking_form.html", {
        "form": form,
        "booking": booking,
        "page_title": "Update Your Booking",
        "button_text": "Save Changes",
    })


@login_required
def booking_delete(request, pk):
    booking = get_object_or_404(
        TravelBooking,
        pk=pk,
        customer=request.user,
    )

    if request.method == "POST":
        booking.delete()
        messages.success(request, "Your booking was deleted.")
        return redirect("booking_list")

    return render(
        request,
        "travel/booking_confirm_delete.html",
        {"booking": booking},
    )

# Staff-only booking management center. Customer routes above remain unchanged.
from django.contrib.admin.views.decorators import staff_member_required


@staff_member_required(login_url="/login/")
def admin_booking_list(request):
    records = TravelBooking.objects.select_related("customer").all().order_by("-created_at")
    bookings = Paginator(records, 12).get_page(request.GET.get("page"))
    return render(request, "travel/admin_booking_list.html", {
        "bookings": bookings,
        "booking_total": bookings.paginator.count,
        "pending_total": records.filter(status="pending").count(),
        "confirmed_total": records.filter(status="confirmed").count(),
        "cancelled_total": records.filter(status="cancelled").count(),
    })


@staff_member_required(login_url="/login/")
def admin_booking_create(request):
    from .forms import AdminBookingForm
    if request.method == "POST":
        form = AdminBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.save()
            messages.success(request, "Booking created successfully.")
            return redirect("admin_booking_list")
    else:
        form = AdminBookingForm()
    return render(request, "travel/admin_booking_form.html", {
        "form": form, "page_title": "Create Booking", "button_text": "Create Booking"
    })


@staff_member_required(login_url="/login/")
def admin_booking_update(request, pk):
    from .forms import AdminBookingForm
    booking = get_object_or_404(TravelBooking, pk=pk)
    if request.method == "POST":
        form = AdminBookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, "Booking updated successfully.")
            return redirect("admin_booking_list")
    else:
        form = AdminBookingForm(instance=booking)
    return render(request, "travel/admin_booking_form.html", {
        "form": form, "booking": booking, "page_title": "Update Booking", "button_text": "Save Changes"
    })


@staff_member_required(login_url="/login/")
def admin_booking_delete(request, pk):
    booking = get_object_or_404(TravelBooking, pk=pk)
    if request.method == "POST":
        booking.delete()
        messages.success(request, "Booking deleted successfully.")
        return redirect("admin_booking_list")
    return render(request, "travel/admin_booking_delete.html", {"booking": booking})
