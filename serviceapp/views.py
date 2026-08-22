import random
import string
from decimal import Decimal
from django.db.models import Sum, Count
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User

# ==========================================================
# BOOKING ID GENERATOR
# ==========================================================

def generate_booking_id():

    while True:

        random_code = ''.join(
            random.choices(
                string.ascii_uppercase +
                string.digits,
                k=5
            )
        )

        booking_id = (
            f"SAC-{timezone.localdate().year}-"
            f"{random_code}"
        )

        if not Booking.objects.filter(
            booking_id=booking_id
        ).exists():

            return booking_id
        
from django.shortcuts import (
    render,
    get_object_or_404,
    redirect,
)

from django.utils import timezone
from django.db.models import Q

from django.contrib import messages

from django.contrib.auth import (
    login,
    logout,
)

from django.contrib.auth.decorators import login_required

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

from .forms import (
    RegisterForm,
    LoginForm,
    VehicleForm,
    BookingForm,
    ReviewForm,
)
# ==========================================================
# HOME PAGE
# ==========================================================

def home(request):
    """
    ShrivAutoCare homepage.

    Loads active services, current offers,
    service centers and recent reviews.
    """

    today = timezone.localdate()

    # Latest active services
    services = Service.objects.filter(
        is_active=True
    ).select_related(
        'category'
    ).order_by(
        '-created_at'
    )[:6]

    # Currently valid offers
    offers = Offer.objects.filter(
        is_active=True,
        valid_from__lte=today,
        valid_until__gte=today
    ).order_by(
        '-valid_from'
    )[:3]

    # Active service centers
    service_centers = ServiceCenter.objects.filter(
        is_active=True
    )[:3]

    # Recent customer reviews
    reviews = Review.objects.select_related(
        'user',
        'booking'
    ).order_by(
        '-created_at'
    )[:3]

    context = {
        'services': services,
        'offers': offers,
        'service_centers': service_centers,
        'reviews': reviews,
    }

    return render(
        request,
        'home.html',
        context
    )


# ==========================================================
# SERVICES PAGE
# ==========================================================

def services(request):
    """
    Displays all active ShrivAutoCare services.

    Users can search, filter and sort services
    using GET parameters.
    """

    service_list = Service.objects.filter(
        is_active=True
    ).select_related(
        'category'
    )

    categories = Category.objects.all().order_by(
        'name'
    )


    # ------------------------------------------------------
    # SEARCH
    # ------------------------------------------------------

    search_query = request.GET.get(
        'search',
        ''
    ).strip()

    if search_query:

        service_list = service_list.filter(

            Q(
                name__icontains=search_query
            )

            |

            Q(
                description__icontains=search_query
            )

            |

            Q(
                category__name__icontains=search_query
            )

        )


    # ------------------------------------------------------
    # VEHICLE TYPE FILTER
    # ------------------------------------------------------

    vehicle_type = request.GET.get(
        'vehicle_type',
        ''
    )

    if vehicle_type in [
        'car',
        'bike'
    ]:

        service_list = service_list.filter(

            Q(
                vehicle_type=vehicle_type
            )

            |

            Q(
                vehicle_type='both'
            )

        )


    # ------------------------------------------------------
    # CATEGORY FILTER
    # ------------------------------------------------------

    category_id = request.GET.get(
        'category',
        ''
    )

    if category_id.isdigit():

        service_list = service_list.filter(
            category_id=category_id
        )


    # ------------------------------------------------------
    # SORTING
    # ------------------------------------------------------

    sort = request.GET.get(
        'sort',
        'latest'
    )

    if sort == 'price_low':

        service_list = service_list.order_by(
            'price'
        )

    elif sort == 'price_high':

        service_list = service_list.order_by(
            '-price'
        )

    elif sort == 'name':

        service_list = service_list.order_by(
            'name'
        )

    else:

        service_list = service_list.order_by(
            '-created_at'
        )


    context = {
        'services': service_list,
        'categories': categories,

        'search_query': search_query,
        'selected_vehicle': vehicle_type,
        'selected_category': category_id,
        'selected_sort': sort,
    }

    return render(
        request,
        'services.html',
        context
    )


# ==========================================================
# SERVICE DETAILS
# ==========================================================

def service_detail(request, pk):
    """
    Displays complete information
    about one active service.
    """

    service = get_object_or_404(
        Service.objects.select_related(
            'category'
        ),
        pk=pk,
        is_active=True
    )

    related_services = Service.objects.filter(
        is_active=True,
        category=service.category
    ).exclude(
        pk=service.pk
    ).order_by(
        '-created_at'
    )[:3]

    context = {
        'service': service,
        'related_services': related_services,
    }

    return render(
        request,
        'service_detail.html',
        context
    )


# ==========================================================
# USER REGISTRATION
# ==========================================================

def register_view(request):
    """
    Creates a new ShrivAutoCare customer account.
    """

    if request.user.is_authenticated:
        return redirect(
            'dashboard'
        )


    if request.method == 'POST':

        form = RegisterForm(
            request.POST
        )

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            messages.success(
                request,
                "Welcome to ShrivAutoCare! "
                "Your account has been created successfully."
            )

            return redirect(
                'dashboard'
            )

    else:

        form = RegisterForm()


    return render(
        request,
        'register.html',
        {
            'form': form
        }
    )


# ==========================================================
# USER LOGIN
# ==========================================================

def login_view(request):
    """
    Logs a registered customer into ShrivAutoCare.
    """

    if request.user.is_authenticated:
        return redirect(
            'dashboard'
        )


    if request.method == 'POST':

        form = LoginForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(
                request,
                user
            )

            messages.success(
                request,
                f"Welcome back, "
                f"{user.first_name or user.username}!"
            )

            return redirect(
                'dashboard'
            )

    else:

        form = LoginForm()


    return render(
        request,
        'login.html',
        {
            'form': form
        }
    )


# ==========================================================
# USER LOGOUT
# ==========================================================

@login_required
def logout_view(request):
    """
    Logs the current user out.
    """

    logout(request)

    messages.success(
        request,
        "You have been logged out successfully."
    )

    return redirect(
        'home'
    )


# ==========================================================
# CUSTOMER DASHBOARD
# ==========================================================

@login_required
def dashboard(request):
    """
    Displays the logged-in customer's dashboard.
    """

    user = request.user

    vehicles = user.vehicles.all()

    bookings = user.bookings.select_related(
        'vehicle',
        'service',
        'service_center'
    ).order_by(
        '-created_at'
    )[:5]


    context = {

        'vehicles': vehicles,

        'bookings': bookings,

        'vehicle_count':
            vehicles.count(),

        'booking_count':
            user.bookings.count(),

        'completed_count':
            user.bookings.filter(
                status='completed'
            ).count(),

    }


    return render(
        request,
        'dashboard.html',
        context
    )

# ==========================================================
# MY VEHICLES
# ==========================================================

@login_required
def vehicle_list(request):
    """
    Displays only the vehicles owned
    by the currently logged-in user.
    """

    vehicles = Vehicle.objects.filter(
        user=request.user
    ).order_by(
        '-created_at'
    )

    return render(
        request,
        'vehicle_list.html',
        {
            'vehicles': vehicles
        }
    )

# ==========================================================
# ADD VEHICLE
# ==========================================================

@login_required
def vehicle_add(request):
    """
    Allows a logged-in customer
    to add a new vehicle.
    """

    if request.method == 'POST':

        form = VehicleForm(
            request.POST
        )

        if form.is_valid():

            vehicle = form.save(
                commit=False
            )

            # Automatically connect vehicle
            # with logged-in customer
            vehicle.user = request.user

            vehicle.save()

            messages.success(
                request,
                "Vehicle added to your garage successfully."
            )

            return redirect(
                'vehicle_list'
            )

    else:

        form = VehicleForm()


    return render(
        request,
        'vehicle_form.html',
        {
            'form': form,
            'page_title': 'Add Vehicle',
            'button_text': 'Add to My Garage'
        }
    )

# ==========================================================
# VEHICLE DETAILS
# ==========================================================

@login_required
def vehicle_detail(request, pk):
    """
    Displays one vehicle belonging
    to the current logged-in user.
    """

    vehicle = get_object_or_404(
        Vehicle,
        pk=pk,
        user=request.user
    )

    bookings = vehicle.bookings.select_related(
        'service',
        'service_center'
    ).order_by(
        '-created_at'
    )[:5]


    return render(
        request,
        'vehicle_detail.html',
        {
            'vehicle': vehicle,
            'bookings': bookings,
        }
    )

# ==========================================================
# EDIT VEHICLE
# ==========================================================

@login_required
def vehicle_edit(request, pk):
    """
    Allows a customer to edit
    only their own vehicle.
    """

    vehicle = get_object_or_404(
        Vehicle,
        pk=pk,
        user=request.user
    )


    if request.method == 'POST':

        form = VehicleForm(
            request.POST,
            instance=vehicle
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Vehicle details updated successfully."
            )

            return redirect(
                'vehicle_detail',
                pk=vehicle.pk
            )

    else:

        form = VehicleForm(
            instance=vehicle
        )


    return render(
        request,
        'vehicle_form.html',
        {
            'form': form,
            'vehicle': vehicle,
            'page_title': 'Edit Vehicle',
            'button_text': 'Save Changes'
        }
    )

# ==========================================================
# DELETE VEHICLE
# ==========================================================

@login_required
def vehicle_delete(request, pk):
    """
    Deletes only a vehicle owned
    by the logged-in customer.
    """

    vehicle = get_object_or_404(
        Vehicle,
        pk=pk,
        user=request.user
    )


    if request.method == 'POST':

        vehicle_name = (
            f"{vehicle.brand} "
            f"{vehicle.model}"
        )

        vehicle.delete()

        messages.success(
            request,
            f"{vehicle_name} removed from your garage."
        )

        return redirect(
            'vehicle_list'
        )


    return render(
        request,
        'vehicle_confirm_delete.html',
        {
            'vehicle': vehicle
        }
    )

# ==========================================================
# CREATE SERVICE BOOKING
# ==========================================================

@login_required
def booking_create(request):

    # User must have at least one vehicle
    if not request.user.vehicles.exists():

        messages.warning(
            request,
            "Please add a vehicle before booking a service."
        )

        return redirect(
            'vehicle_add'
        )


    # Service can come from service detail page
    selected_service = request.GET.get(
        'service'
    )


    if request.method == 'POST':

        form = BookingForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():

            booking = form.save(
                commit=False
            )

            booking.user = request.user

            booking.booking_id = (
                generate_booking_id()
            )

            booking.estimated_amount = (
                booking.service.price
            )

            booking.status = 'pending'

            booking.save()


            messages.success(
                request,
                f"Booking {booking.booking_id} "
                f"created successfully."
            )


            return redirect(
                'booking_success',
                pk=booking.pk
            )

    else:

        initial = {}

        if (
            selected_service and
            selected_service.isdigit()
        ):

            service = Service.objects.filter(
                pk=selected_service,
                is_active=True
            ).first()

            if service:

                initial['service'] = service


        form = BookingForm(
            user=request.user,
            initial=initial
        )


    return render(
        request,
        'booking_form.html',
        {
            'form': form
        }
    )

@login_required
def booking_success(request, pk):

    booking = get_object_or_404(
        Booking.objects.select_related(
            'vehicle',
            'service',
            'service_center'
        ),
        pk=pk,
        user=request.user
    )


    return render(
        request,
        'booking_success.html',
        {
            'booking': booking
        }
    )

# ==========================================================
# MY BOOKINGS
# ==========================================================

@login_required
def booking_list(request):

    bookings = Booking.objects.filter(
        user=request.user
    ).select_related(
        'vehicle',
        'service',
        'service_center'
    ).order_by(
        '-created_at'
    )

    return render(
        request,
        'booking_list.html',
        {
            'bookings': bookings
        }
    )


# ==========================================================
# BOOKING TRACKING
# ==========================================================

@login_required
def booking_detail(request, pk):

    booking = get_object_or_404(
        Booking.objects.select_related(
            'vehicle',
            'service',
            'service_center',
            'mechanic'
        ),
        pk=pk,
        user=request.user
    )

    status_order = [
        'pending',
        'confirmed',
        'received',
        'inspection',
        'service',
        'quality',
        'ready',
        'completed',
    ]

    current_index = -1

    if booking.status in status_order:
        current_index = status_order.index(
            booking.status
        )

    status_steps = []

    labels = {
        'pending': 'Booking Pending',
        'confirmed': 'Booking Confirmed',
        'received': 'Vehicle Received',
        'inspection': 'Inspection',
        'service': 'Service In Progress',
        'quality': 'Quality Check',
        'ready': 'Ready for Delivery',
        'completed': 'Service Completed',
    }

    for index, status in enumerate(status_order):

        if booking.status == 'cancelled':

            state = 'inactive'

        elif index < current_index:

            state = 'completed'

        elif index == current_index:

            state = 'active'

        else:

            state = 'inactive'

        status_steps.append({
            'status': status,
            'label': labels[status],
            'state': state,
        })

    return render(
        request,
        'booking_detail.html',
        {
            'booking': booking,
            'status_steps': status_steps,
        }
    )

# ==========================================================
# SERVICE HISTORY
# ==========================================================

@login_required
def service_history(request):
    """
    Displays completed service bookings
    belonging only to the logged-in customer.
    """

    completed_bookings = Booking.objects.filter(
        user=request.user,
        status='completed'
    ).select_related(
        'vehicle',
        'service',
        'service_center',
        'mechanic'
    ).order_by(
        '-booking_date',
        '-created_at'
    )

    return render(
        request,
        'service_history.html',
        {
            'completed_bookings': completed_bookings
        }
    )

# ==========================================================
# INVOICE
# ==========================================================

@login_required
def invoice_detail(request, booking_pk):
    """
    Displays an invoice for a completed booking.

    If an invoice does not exist yet,
    a demo invoice is automatically generated.
    """

    booking = get_object_or_404(
        Booking.objects.select_related(
            'vehicle',
            'service',
            'service_center',
            'mechanic'
        ),
        pk=booking_pk,
        user=request.user,
        status='completed'
    )


    # ------------------------------------------------------
    # Invoice calculation
    # ------------------------------------------------------

    service_amount = booking.estimated_amount

    parts_amount = Decimal('0.00')

    discount = Decimal('0.00')

    taxable_amount = (
        service_amount
        + parts_amount
        - discount
    )

    # Demo project tax calculation
    tax = (
        taxable_amount
        * Decimal('0.18')
    ).quantize(
        Decimal('0.01')
    )

    total_amount = (
        taxable_amount
        + tax
    ).quantize(
        Decimal('0.01')
    )


    # ------------------------------------------------------
    # Invoice number
    # ------------------------------------------------------

    invoice_number = (
        f"SACINV-"
        f"{booking.booking_date.year}-"
        f"{booking.pk:05d}"
    )


    # ------------------------------------------------------
    # Create invoice if not already created
    # ------------------------------------------------------

    invoice, created = Invoice.objects.get_or_create(

        booking=booking,

        defaults={
            'invoice_number': invoice_number,

            'service_amount':
                service_amount,

            'parts_amount':
                parts_amount,

            'discount':
                discount,

            'tax':
                tax,

            'total_amount':
                total_amount,

            'payment_method':
                'cash',
        }

    )


    return render(
        request,
        'invoice_detail.html',
        {
            'booking': booking,
            'invoice': invoice,
        }
    )

# ==========================================================
# OFFERS PAGE
# ==========================================================

def offers_page(request):

    today = timezone.localdate()

    offers = Offer.objects.filter(
        is_active=True,
        valid_from__lte=today,
        valid_until__gte=today
    ).order_by(
        'valid_until'
    )

    return render(
        request,
        'offers.html',
        {
            'offers': offers
        }
    )

# ==========================================================
# ADD SERVICE REVIEW
# ==========================================================

@login_required
def review_create(request, booking_pk):

    booking = get_object_or_404(
        Booking.objects.select_related(
            'vehicle',
            'service',
            'service_center'
        ),
        pk=booking_pk,
        user=request.user,
        status='completed'
    )

    # One review per booking
    if Review.objects.filter(
        booking=booking
    ).exists():

        messages.info(
            request,
            "You have already reviewed this service."
        )

        return redirect(
            'service_history'
        )

    if request.method == 'POST':

        form = ReviewForm(
            request.POST
        )

        if form.is_valid():

            review = form.save(
                commit=False
            )

            review.user = request.user
            review.booking = booking

            review.save()

            messages.success(
                request,
                "Thank you! Your review has been submitted."
            )

            return redirect(
                'service_history'
            )

    else:

        form = ReviewForm()

    return render(
        request,
        'review_form.html',
        {
            'form': form,
            'booking': booking,
        }
    )

# ==========================================================
# MANAGEMENT DASHBOARD
# ==========================================================

@staff_member_required
def management_dashboard(request):

    # ------------------------------------------------------
    # Main Statistics
    # ------------------------------------------------------

    total_customers = User.objects.filter(
        is_staff=False
    ).count()

    total_vehicles = Vehicle.objects.count()

    total_bookings = Booking.objects.count()

    completed_services = Booking.objects.filter(
        status='completed'
    ).count()

    pending_bookings = Booking.objects.filter(
        status='pending'
    ).count()

    active_jobs = Booking.objects.filter(
        status__in=[
            'confirmed',
            'received',
            'inspection',
            'service',
            'quality',
            'ready',
        ]
    ).count()


    # ------------------------------------------------------
    # Revenue
    # ------------------------------------------------------

    revenue_data = Invoice.objects.aggregate(
        total=Sum('total_amount')
    )

    total_revenue = (
        revenue_data['total']
        or 0
    )


    # ------------------------------------------------------
    # Recent Bookings
    # ------------------------------------------------------

    recent_bookings = Booking.objects.select_related(
        'user',
        'vehicle',
        'service',
        'service_center'
    ).order_by(
        '-created_at'
    )[:6]


    # ------------------------------------------------------
    # Booking Status Counts
    # ------------------------------------------------------

    booking_statuses = Booking.objects.values(
        'status'
    ).annotate(
        total=Count('id')
    ).order_by(
        'status'
    )

    status_counts = {
        item['status']: item['total']
        for item in booking_statuses
    }


    # ------------------------------------------------------
    # Recent Reviews
    # ------------------------------------------------------

    recent_reviews = Review.objects.select_related(
        'user',
        'booking',
        'booking__service'
    ).order_by(
        '-created_at'
    )[:5]


    # ------------------------------------------------------
    # Active Offers
    # ------------------------------------------------------

    today = timezone.localdate()

    active_offers = Offer.objects.filter(
        is_active=True,
        valid_from__lte=today,
        valid_until__gte=today
    ).order_by(
        'valid_until'
    )[:4]


    # ------------------------------------------------------
    # Service Centers
    # ------------------------------------------------------

    service_centers = ServiceCenter.objects.filter(
        is_active=True
    ).prefetch_related(
        'mechanics'
    )[:4]


    context = {

        'total_customers':
            total_customers,

        'total_vehicles':
            total_vehicles,

        'total_bookings':
            total_bookings,

        'completed_services':
            completed_services,

        'pending_bookings':
            pending_bookings,

        'active_jobs':
            active_jobs,

        'total_revenue':
            total_revenue,

        'recent_bookings':
            recent_bookings,

        'status_counts':
            status_counts,

        'recent_reviews':
            recent_reviews,

        'active_offers':
            active_offers,

        'service_centers':
            service_centers,
    }

    return render(
        request,
        'management_dashboard.html',
        context
    )