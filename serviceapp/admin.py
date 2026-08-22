from django.contrib import admin

from .models import (
    Category,
    Service,
    Vehicle,
    ServiceCenter,
    Mechanic,
    Booking,
    Invoice,
    Review,
    Offer,
)


# ---------------------------------------------------------
# ADMIN SITE BRANDING
# ---------------------------------------------------------

admin.site.site_header = "ShrivAutoCare Administration"
admin.site.site_title = "ShrivAutoCare Admin"
admin.site.index_title = "Smart Vehicle Service Management"


# ---------------------------------------------------------
# CATEGORY ADMIN
# ---------------------------------------------------------

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'created_at',
    )

    search_fields = (
        'name',
        'description',
    )

    ordering = (
        'name',
    )


# ---------------------------------------------------------
# SERVICE ADMIN
# ---------------------------------------------------------

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'vehicle_type',
        'price',
        'duration',
        'is_active',
        'created_at',
    )

    list_filter = (
        'vehicle_type',
        'category',
        'is_active',
    )

    search_fields = (
        'name',
        'description',
        'category__name',
    )

    ordering = (
        '-created_at',
    )


# ---------------------------------------------------------
# VEHICLE ADMIN
# ---------------------------------------------------------

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        'registration_number',
        'brand',
        'model',
        'vehicle_type',
        'user',
        'fuel_type',
        'current_km',
    )

    list_filter = (
        'vehicle_type',
        'fuel_type',
        'brand',
    )

    search_fields = (
        'registration_number',
        'brand',
        'model',
        'user__username',
        'user__email',
    )

    ordering = (
        'brand',
        'model',
    )


# ---------------------------------------------------------
# SERVICE CENTER ADMIN
# ---------------------------------------------------------

@admin.register(ServiceCenter)
class ServiceCenterAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'city',
        'phone',
        'rating',
        'opening_time',
        'closing_time',
        'is_active',
    )

    list_filter = (
        'city',
        'is_active',
    )

    search_fields = (
        'name',
        'city',
        'phone',
        'email',
    )


# ---------------------------------------------------------
# MECHANIC ADMIN
# ---------------------------------------------------------

@admin.register(Mechanic)
class MechanicAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'specialization',
        'service_center',
        'experience',
        'phone',
        'is_available',
    )

    list_filter = (
        'service_center',
        'is_available',
    )

    search_fields = (
        'name',
        'specialization',
        'phone',
        'service_center__name',
    )


# ---------------------------------------------------------
# BOOKING ADMIN
# ---------------------------------------------------------

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'booking_id',
        'user',
        'vehicle',
        'service',
        'service_center',
        'booking_date',
        'booking_time',
        'status',
        'estimated_amount',
    )

    list_filter = (
        'status',
        'booking_date',
        'service_center',
        'service',
    )

    search_fields = (
        'booking_id',
        'user__username',
        'user__email',
        'vehicle__registration_number',
        'service__name',
        'service_center__name',
    )

    ordering = (
        '-created_at',
    )

    readonly_fields = (
        'created_at',
    )


# ---------------------------------------------------------
# INVOICE ADMIN
# ---------------------------------------------------------

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        'invoice_number',
        'booking',
        'service_amount',
        'parts_amount',
        'discount',
        'tax',
        'total_amount',
        'payment_method',
        'created_at',
    )

    list_filter = (
        'payment_method',
        'created_at',
    )

    search_fields = (
        'invoice_number',
        'booking__booking_id',
        'booking__user__username',
    )

    ordering = (
        '-created_at',
    )

    readonly_fields = (
        'created_at',
    )


# ---------------------------------------------------------
# REVIEW ADMIN
# ---------------------------------------------------------

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'booking',
        'rating',
        'created_at',
    )

    list_filter = (
        'rating',
        'created_at',
    )

    search_fields = (
        'user__username',
        'booking__booking_id',
        'comment',
    )

    ordering = (
        '-created_at',
    )


# ---------------------------------------------------------
# OFFER ADMIN
# ---------------------------------------------------------

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'coupon_code',
        'discount',
        'valid_from',
        'valid_until',
        'is_active',
    )

    list_filter = (
        'is_active',
        'valid_from',
        'valid_until',
    )

    search_fields = (
        'title',
        'coupon_code',
        'description',
    )

    ordering = (
        '-valid_from',
    )