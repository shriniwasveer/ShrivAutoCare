from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.utils import timezone

from .models import (
    Vehicle,
    Service,
    ServiceCenter,
    Booking,
    Review,
)


# ==========================================================
# USER REGISTRATION FORM
# ==========================================================

class RegisterForm(forms.ModelForm):

    full_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter your full name'
            }
        )
    )

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'placeholder': 'Enter your email'
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Create password'
            }
        )
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Confirm password'
            }
        )
    )

    class Meta:
        model = User

        fields = [
            'full_name',
            'username',
            'email',
            'password',
            'confirm_password',
        ]

        widgets = {
            'username': forms.TextInput(
                attrs={
                    'placeholder': 'Choose username'
                }
            ),
        }

    def clean_email(self):

        email = self.cleaned_data.get('email')

        if User.objects.filter(
            email__iexact=email
        ).exists():

            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get(
            'confirm_password'
        )

        if password and confirm_password:

            if password != confirm_password:

                self.add_error(
                    'confirm_password',
                    "Passwords do not match."
                )

        return cleaned_data

    def save(self, commit=True):

        user = super().save(commit=False)

        full_name = self.cleaned_data[
            'full_name'
        ].strip()

        name_parts = full_name.split(
            ' ',
            1
        )

        user.first_name = name_parts[0]

        if len(name_parts) > 1:
            user.last_name = name_parts[1]

        user.email = self.cleaned_data[
            'email'
        ]

        user.set_password(
            self.cleaned_data['password']
        )

        if commit:
            user.save()

        return user


# ==========================================================
# CUSTOM LOGIN FORM
# ==========================================================

class LoginForm(AuthenticationForm):

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Username'
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Password'
            }
        )
    )


# ==========================================================
# VEHICLE FORM
# ==========================================================

class VehicleForm(forms.ModelForm):
    """
    Form used by customers to add or edit
    their car or bike.
    """

    class Meta:
        model = Vehicle

        fields = [
            'vehicle_type',
            'brand',
            'model',
            'registration_number',
            'manufacturing_year',
            'fuel_type',
            'current_km',
            'nickname',
        ]

        widgets = {

            'vehicle_type': forms.Select(
                attrs={
                    'class': 'vehicle-form-control'
                }
            ),

            'brand': forms.TextInput(
                attrs={
                    'placeholder': 'Example: Honda'
                }
            ),

            'model': forms.TextInput(
                attrs={
                    'placeholder': 'Example: City'
                }
            ),

            'registration_number': forms.TextInput(
                attrs={
                    'placeholder': 'Example: MH24AB1234'
                }
            ),

            'manufacturing_year': forms.NumberInput(
                attrs={
                    'placeholder': 'Example: 2022',
                    'min': '1990',
                    'max': '2030',
                }
            ),

            'fuel_type': forms.Select(
                attrs={
                    'class': 'vehicle-form-control'
                }
            ),

            'current_km': forms.NumberInput(
                attrs={
                    'placeholder': 'Example: 24500',
                    'min': '0',
                }
            ),

            'nickname': forms.TextInput(
                attrs={
                    'placeholder': 'Example: My Beast'
                }
            ),
        }

    def clean_registration_number(self):

        registration_number = (
            self.cleaned_data[
                'registration_number'
            ]
            .replace(' ', '')
            .upper()
        )

        existing_vehicle = Vehicle.objects.filter(
            registration_number__iexact=registration_number
        )

        # When editing, ignore the current vehicle
        if self.instance.pk:

            existing_vehicle = existing_vehicle.exclude(
                pk=self.instance.pk
            )

        if existing_vehicle.exists():

            raise forms.ValidationError(
                "A vehicle with this registration number already exists."
            )

        return registration_number


# ==========================================================
# SERVICE BOOKING FORM
# ==========================================================

class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking

        fields = [
            'vehicle',
            'service',
            'service_center',
            'booking_date',
            'booking_time',
            'notes',
        ]

        widgets = {

            'vehicle': forms.Select(),

            'service': forms.Select(),

            'service_center': forms.Select(),

            'booking_date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),

            'booking_time': forms.TimeInput(
                attrs={
                    'type': 'time'
                }
            ),

            'notes': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder':
                        'Tell us anything we should know about your vehicle...'
                }
            ),
        }

    def __init__(self, *args, user=None, **kwargs):

        super().__init__(*args, **kwargs)

        # Only current user's vehicles
        if user:

            self.fields['vehicle'].queryset = (
                Vehicle.objects.filter(
                    user=user
                ).order_by(
                    'brand',
                    'model'
                )
            )

        else:

            self.fields['vehicle'].queryset = (
                Vehicle.objects.none()
            )

        # Only active services
        self.fields['service'].queryset = (
            Service.objects.filter(
                is_active=True
            ).order_by(
                'name'
            )
        )

        # Only active service centers
        self.fields['service_center'].queryset = (
            ServiceCenter.objects.filter(
                is_active=True
            ).order_by(
                'city',
                'name'
            )
        )

    def clean_booking_date(self):

        booking_date = self.cleaned_data.get(
            'booking_date'
        )

        if (
            booking_date and
            booking_date < timezone.localdate()
        ):

            raise forms.ValidationError(
                "Please select today or a future date."
            )

        return booking_date


# ==========================================================
# REVIEW FORM
# ==========================================================

class ReviewForm(forms.ModelForm):

    RATING_CHOICES = [
        (5, '5 - Excellent'),
        (4, '4 - Very Good'),
        (3, '3 - Good'),
        (2, '2 - Average'),
        (1, '1 - Poor'),
    ]

    rating = forms.ChoiceField(
        choices=RATING_CHOICES,
        widget=forms.Select()
    )

    class Meta:
        model = Review

        fields = [
            'rating',
            'comment',
        ]

        widgets = {
            'comment': forms.Textarea(
                attrs={
                    'rows': 5,
                    'placeholder':
                        'Tell us about your service experience...'
                }
            ),
        }

    def clean_rating(self):

        rating = int(
            self.cleaned_data['rating']
        )

        if rating < 1 or rating > 5:

            raise forms.ValidationError(
                "Please select a rating between 1 and 5."
            )

        return rating