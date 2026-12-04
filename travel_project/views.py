
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from bookings.forms import SignupForm, ProfileForm
from bookings.models import UserProfile
from django.contrib import messages


def home(request):
    context = {
        "title": "Travel & Adventure Management System",
        "places": [
            {
                "name": "India",
                "subtitle": "Culture, nature and unforgettable experiences",
                "image": "https://images.unsplash.com/photo-1524492412937-b28074a5d7da?auto=format&fit=crop&w=1200&q=80",
            },
            {
                "name": "Maldives",
                "subtitle": "Tropical beaches and crystal-clear waters",
                "image": "https://images.unsplash.com/photo-1514282401047-d79a71a590e8?auto=format&fit=crop&w=1200&q=80",
            },
            {
                "name": "Switzerland",
                "subtitle": "Mountains, lakes and scenic adventures",
                "image": "https://images.unsplash.com/photo-1527668752968-14dc70a27c95?auto=format&fit=crop&w=1200&q=80",
            },
            {
                "name": "Dubai",
                "subtitle": "Luxury, desert adventures and modern wonders",
                "image": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?auto=format&fit=crop&w=1200&q=80",
            },
        ],
        "destinations": [
            {
                "name": "Kerala",
                "description": "Relax among backwaters, beaches, hills and greenery.",
                "image": "https://images.unsplash.com/photo-1602216056096-3b40cc0c9944?auto=format&fit=crop&w=1000&q=80",
            },
            {
                "name": "Manali",
                "description": "Experience mountains, snow, trekking and valleys.",
                "image": "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?auto=format&fit=crop&w=1000&q=80",
            },
            {
                "name": "Goa",
                "description": "Enjoy beaches, adventure activities and nightlife.",
                "image": "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?auto=format&fit=crop&w=1000&q=80",
            },
        ],
        "packages": [
            {
                "name": "Mountain Adventure",
                "duration": "5 Days / 4 Nights",
                "price": "₹15,000",
                "details": "Hotel + Transport + Activities",
                "image": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1000&q=80",
            },
            {
                "name": "Beach Holiday",
                "duration": "4 Days / 3 Nights",
                "price": "₹12,000",
                "details": "Hotel + Transport + Activities",
                "image": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1000&q=80",
            },
            {
                "name": "Wildlife Safari",
                "duration": "3 Days / 2 Nights",
                "price": "₹10,000",
                "details": "Stay + Transport + Guide",
                "image": "https://images.unsplash.com/photo-1516426122078-c23e76319801?auto=format&fit=crop&w=1000&q=80",
            },
        ],
        "activities": [
            {
                "name": "Trekking",
                "description": "Explore trails and breathtaking landscapes.",
                "icon": "🥾",
            },
            {
                "name": "River Rafting",
                "description": "Enjoy exciting river rapids and outdoor adventure.",
                "icon": "🚣",
            },
            {
                "name": "Camping",
                "description": "Spend peaceful nights under the stars.",
                "icon": "⛺",
            },
        ],
        "features": [
            {"name": "Hotels", "icon": "🏨", "text": "Comfortable selected stays."},
            {"name": "Transportation", "icon": "🚌", "text": "Reliable travel arrangements."},
            {"name": "Travelers", "icon": "👥", "text": "Plan memorable experiences."},
            {"name": "Tour Guides", "icon": "🧭", "text": "Experienced guides for your journey."},
            {"name": "Reviews", "icon": "⭐", "text": "Read traveler experiences."},
        ],
        "itinerary": [
            {"day": "Day 1", "title": "Arrival", "text": "Check in and explore the local area."},
            {"day": "Day 2", "title": "Adventure", "text": "Enjoy sightseeing and activities."},
            {"day": "Day 3", "title": "Explore", "text": "Visit attractions and experience local culture."},
            {"day": "Day 4", "title": "Relax", "text": "Enjoy free time and shopping."},
            {"day": "Day 5", "title": "Departure", "text": "Return home with wonderful memories."},
        ],
        "testimonials": [
            {"name": "Ananya", "text": "The trip was beautifully planned and enjoyable!"},
            {"name": "Rahul", "text": "The package was affordable and the activities were amazing."},
            {"name": "Priya", "text": "A wonderful travel experience. I would book again."},
        ],
        "featured_deal": {
            "name": "Tropical Bali Getaway",
            "price": "₹899",
            "available": True,
        },
    }
    return render(request, "travel/home.html", context)


def register_view(request):
    if request.user.is_authenticated:
        return redirect("user")
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        UserProfile.objects.get_or_create(user=user)
        messages.success(request, "Your account is ready. Please sign in.")
        return redirect("login")
    return render(request, "travel/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("user")
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Welcome back!")
            return redirect("admin_booking_list" if user.is_staff else "user")
        messages.error(request, "Invalid username or password.")
    return render(request, "travel/login.html")


@login_required
def user_view(request):
    return render(request, "travel/user.html")


@login_required
def profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile, user=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your profile has been updated.")
        return redirect("profile")
    return render(request, "travel/profile.html", {"form": form, "profile": profile})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("home")
