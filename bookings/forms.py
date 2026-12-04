from django import forms
from django.utils import timezone
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import TravelBooking, UserProfile


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"autocomplete": "email"}))
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")
    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email


class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField(required=True)
    class Meta:
        model = UserProfile
        fields = ("photo",)
        widgets = {"photo": forms.ClearableFileInput(attrs={"accept": ".jpg,.jpeg,.png,image/jpeg,image/png"})}
    def __init__(self, *args, user, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
        self.fields["first_name"].initial = user.first_name
        self.fields["last_name"].initial = user.last_name
        self.fields["email"].initial = user.email
    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exclude(pk=self.user.pk).exists():
            raise forms.ValidationError("That email is already used by another account.")
        return email
    def save(self, commit=True):
        profile = super().save(commit=commit)
        self.user.first_name = self.cleaned_data["first_name"].strip()
        self.user.last_name = self.cleaned_data["last_name"].strip()
        self.user.email = self.cleaned_data["email"]
        if commit:
            self.user.save(update_fields=["first_name", "last_name", "email"])
        return profile


class TravelBookingForm(forms.ModelForm):
    travel_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}), input_formats=["%Y-%m-%d"])
    class Meta:
        model = TravelBooking
        fields = ["package", "destination", "travel_date", "travelers", "contact_phone", "special_requests"]
        widgets = {"destination": forms.TextInput(attrs={"placeholder": "Where would you like to go?"}), "travelers": forms.NumberInput(attrs={"min": 1, "max": 30}), "contact_phone": forms.TextInput(attrs={"placeholder": "Optional contact number"}), "special_requests": forms.Textarea(attrs={"rows": 4, "placeholder": "Optional special requests"})}
    def clean_travel_date(self):
        date = self.cleaned_data["travel_date"]
        if date < timezone.localdate():
            raise forms.ValidationError("Travel date cannot be in the past.")
        return date
    def clean_travelers(self):
        count = self.cleaned_data["travelers"]
        if not 1 <= count <= 30:
            raise forms.ValidationError("Choose between 1 and 30 travelers.")
        return count

class AdminBookingForm(TravelBookingForm):
    class Meta(TravelBookingForm.Meta):
        fields = ["customer"] + TravelBookingForm.Meta.fields + ["status", "admin_notes"]
