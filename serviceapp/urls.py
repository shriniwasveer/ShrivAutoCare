from django.urls import path
from . import views


urlpatterns = [

    # Home
    path(
        '',
        views.home,
        name='home'
    ),

    # Services
    path(
        'services/',
        views.services,
        name='services'
    ),

    # Service Details
    path(
        'services/<int:pk>/',
        views.service_detail,
        name='service_detail'
    ),

    # Registration
    path(
        'register/',
        views.register_view,
        name='register'
    ),

    # Login
    path(
        'login/',
        views.login_view,
        name='login'
    ),

    # Logout
    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    # Customer Dashboard
    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    # My Vehicles
path(
    'vehicles/',
    views.vehicle_list,
    name='vehicle_list'
),

# Add Vehicle
path(
    'vehicles/add/',
    views.vehicle_add,
    name='vehicle_add'
),

# Vehicle Details
path(
    'vehicles/<int:pk>/',
    views.vehicle_detail,
    name='vehicle_detail'
),

# Edit Vehicle
path(
    'vehicles/<int:pk>/edit/',
    views.vehicle_edit,
    name='vehicle_edit'
),

# Delete Vehicle
path(
    'vehicles/<int:pk>/delete/',
    views.vehicle_delete,
    name='vehicle_delete'
),

# Create Booking
path(
    'booking/',
    views.booking_create,
    name='booking_create'
),

# Booking Success
path(
    'booking/<int:pk>/success/',
    views.booking_success,
    name='booking_success'
),

# My Bookings
path(
    'bookings/',
    views.booking_list,
    name='booking_list'
),

# Booking Tracking
path(
    'bookings/<int:pk>/',
    views.booking_detail,
    name='booking_detail'
),

# Service History
path(
    'service-history/',
    views.service_history,
    name='service_history'
),

# Invoice
path(
    'invoice/<int:booking_pk>/',
    views.invoice_detail,
    name='invoice_detail'
),

path(
    'offers/',
    views.offers_page,
    name='offers'
),

# Add Review
path(
    'review/<int:booking_pk>/',
    views.review_create,
    name='review_create'
),

# Custom Management Dashboard
path(
    'management/',
    views.management_dashboard,
    name='management_dashboard'
),

]