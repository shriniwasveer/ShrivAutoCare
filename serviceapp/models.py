from django.db import models
from django.contrib.auth.models import User


# =========================================================
# CATEGORY MODEL
# Stores different types of vehicle services.
# Example: General Service, Engine Care, Brake Service
# =========================================================
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    image = models.ImageField(
        upload_to='categories/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def __str__(self):
        return self.name


# =========================================================
# SERVICE MODEL
# Stores all services available on ShrivAutoCare.
# =========================================================
class Service(models.Model):

    VEHICLE_TYPES = [
        ('car', 'Car'),
        ('bike', 'Bike'),
        ('both', 'Car & Bike'),
    ]

    name = models.CharField(max_length=150)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='services'
    )

    vehicle_type = models.CharField(
        max_length=10,
        choices=VEHICLE_TYPES
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    duration = models.PositiveIntegerField(
        help_text="Estimated duration in minutes"
    )

    image = models.ImageField(
        upload_to='services/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# =========================================================
# VEHICLE MODEL
# Stores vehicles added by registered users.
# =========================================================
class Vehicle(models.Model):

    VEHICLE_TYPES = [
        ('car', 'Car'),
        ('bike', 'Bike'),
    ]

    FUEL_TYPES = [
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('cng', 'CNG'),
        ('electric', 'Electric'),
        ('hybrid', 'Hybrid'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='vehicles'
    )

    vehicle_type = models.CharField(
        max_length=10,
        choices=VEHICLE_TYPES
    )

    brand = models.CharField(max_length=100)

    model = models.CharField(max_length=100)

    registration_number = models.CharField(
        max_length=20,
        unique=True
    )

    manufacturing_year = models.PositiveIntegerField()

    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_TYPES
    )

    current_km = models.PositiveIntegerField(default=0)

    nickname = models.CharField(
        max_length=100,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.model} - {self.registration_number}"


# =========================================================
# SERVICE CENTER MODEL
# Stores ShrivAutoCare service center information.
# =========================================================
class ServiceCenter(models.Model):

    name = models.CharField(max_length=150)

    address = models.TextField()

    city = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    email = models.EmailField(blank=True)

    opening_time = models.TimeField()

    closing_time = models.TimeField()

    rating = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        default=4.0
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.city}"


# =========================================================
# MECHANIC MODEL
# Stores mechanic information.
# =========================================================
class Mechanic(models.Model):

    name = models.CharField(max_length=150)

    specialization = models.CharField(max_length=150)

    phone = models.CharField(max_length=15)

    experience = models.PositiveIntegerField(
        help_text="Experience in years"
    )

    service_center = models.ForeignKey(
        ServiceCenter,
        on_delete=models.CASCADE,
        related_name='mechanics'
    )

    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# =========================================================
# BOOKING MODEL
# Stores service bookings created by users.
# =========================================================
class Booking(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('received', 'Vehicle Received'),
        ('inspection', 'Inspection'),
        ('service', 'In Service'),
        ('quality', 'Quality Check'),
        ('ready', 'Ready'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    service_center = models.ForeignKey(
        ServiceCenter,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    mechanic = models.ForeignKey(
        Mechanic,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bookings'
    )

    booking_id = models.CharField(
        max_length=30,
        unique=True
    )

    booking_date = models.DateField()

    booking_time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    estimated_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    notes = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.booking_id


# =========================================================
# INVOICE MODEL
# Stores final invoice details after service.
# =========================================================
class Invoice(models.Model):

    PAYMENT_METHODS = [
        ('cash', 'Cash'),
        ('demo', 'Demo Payment'),
    ]

    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='invoice'
    )

    invoice_number = models.CharField(
        max_length=30,
        unique=True
    )

    service_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    parts_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    tax = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS,
        default='cash'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.invoice_number


# =========================================================
# REVIEW MODEL
# Stores reviews submitted by customers.
# =========================================================
class Review(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='review'
    )

    rating = models.PositiveIntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.rating} Stars"


# =========================================================
# OFFER MODEL
# Stores special discounts and coupon offers.
# =========================================================
class Offer(models.Model):

    title = models.CharField(max_length=150)

    description = models.TextField()

    discount = models.PositiveIntegerField(
        help_text="Discount percentage"
    )

    coupon_code = models.CharField(
        max_length=30,
        unique=True
    )

    valid_from = models.DateField()

    valid_until = models.DateField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title