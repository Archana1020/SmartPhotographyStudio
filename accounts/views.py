from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User

from studio_booking.models import Booking, Album, Photo, Notification
from studio_booking.forms import PhotoForm


# =========================
# CUSTOMER REGISTRATION
# =========================

def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('/accounts/dashboard/')

    else:

        form = UserCreationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# =========================
# ROLE BASED LOGIN
# =========================

def role_based_login(request):

    if request.user.is_authenticated:

        if request.user.is_staff:

            return redirect('/accounts/admin-dashboard/')

        return redirect('/accounts/dashboard/')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_staff:

                return redirect('/accounts/admin-dashboard/')

            return redirect('/accounts/dashboard/')

        return render(
            request,
            'accounts/login.html',
            {
                'error': 'Invalid username or password.'
            }
        )

    return render(
        request,
        'accounts/login.html'
    )


# =========================
# CUSTOMER DASHBOARD
# =========================

@login_required(login_url='/accounts/login/')
def dashboard(request):

    bookings = Booking.objects.filter(
        customer=request.user
    ).order_by('-booking_date')

    unread_notifications = Notification.objects.filter(
        customer=request.user,
        is_read=False
    ).count()

    return render(
        request,
        'accounts/dashboard.html',
        {
            'bookings': bookings,
            'unread_notifications': unread_notifications
        }
    )


# =========================
# CUSTOMER NOTIFICATIONS
# =========================

@login_required(login_url='/accounts/login/')
def notifications(request):

    notifications = Notification.objects.filter(
        customer=request.user
    ).order_by('-created_at')

    Notification.objects.filter(
        customer=request.user,
        is_read=False
    ).update(
        is_read=True
    )

    return render(
        request,
        'accounts/notifications.html',
        {
            'notifications': notifications
        }
    )


# =========================
# MY BOOKINGS
# =========================

@login_required(login_url='/accounts/login/')
def my_bookings(request):

    bookings = Booking.objects.filter(
        customer=request.user
    ).order_by('-booking_date')

    return render(
        request,
        'accounts/my_bookings.html',
        {
            'bookings': bookings
        }
    )


# =========================
# CUSTOMER PROFILE
# =========================

@login_required(login_url='/accounts/login/')
def profile(request):

    user = request.user

    if request.method == 'POST':

        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')

        user.save()

        return redirect('profile')

    return render(
        request,
        'accounts/profile.html'
    )


# =========================
# MY ALBUMS
# =========================

@login_required(login_url='/accounts/login/')
def my_albums(request):

    albums = Album.objects.filter(
        customer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'accounts/my_albums.html',
        {
            'albums': albums
        }
    )


# =========================
# ALBUM DETAIL
# =========================

@login_required(login_url='/accounts/login/')
def album_detail(request, album_id):

    album = get_object_or_404(
        Album,
        id=album_id,
        customer=request.user
    )

    photos = album.photos.all().order_by('-uploaded_at')

    return render(
        request,
        'studio_booking/album_detail.html',
        {
            'album': album,
            'photos': photos
        }
    )


# =========================
# ADMIN DASHBOARD
# =========================

@staff_member_required(login_url='/accounts/login/')
def admin_dashboard(request):

    total_customers = User.objects.filter(
        is_staff=False
    ).count()

    total_bookings = Booking.objects.count()

    pending_bookings = Booking.objects.filter(
        status='Pending'
    ).count()

    confirmed_bookings = Booking.objects.filter(
        status='Confirmed'
    ).count()

    total_albums = Album.objects.count()

    total_photos = Photo.objects.count()

    context = {
        'total_customers': total_customers,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'confirmed_bookings': confirmed_bookings,
        'total_albums': total_albums,
        'total_photos': total_photos,
    }

    return render(
        request,
        'accounts/admin_dashboard.html',
        context
    )


# =========================
# ADMIN BOOKING MANAGEMENT
# =========================

@staff_member_required(login_url='/accounts/login/')
def booking_management(request):

    if request.method == 'POST':

        booking_id = request.POST.get('booking_id')
        new_status = request.POST.get('status')

        booking = get_object_or_404(
            Booking,
            id=booking_id
        )

        valid_statuses = [
            'Pending',
            'Confirmed',
            'Completed',
            'Cancelled',
        ]

        if new_status in valid_statuses:

            booking.status = new_status

            booking.save()

        return redirect('booking_management')

    bookings = Booking.objects.select_related(
        'customer'
    ).order_by(
        '-booking_date',
        '-booking_time'
    )

    total_bookings = Booking.objects.count()

    pending_bookings = Booking.objects.filter(
        status='Pending'
    ).count()

    confirmed_bookings = Booking.objects.filter(
        status='Confirmed'
    ).count()

    completed_bookings = Booking.objects.filter(
        status='Completed'
    ).count()

    cancelled_bookings = Booking.objects.filter(
        status='Cancelled'
    ).count()

    context = {
        'bookings': bookings,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'confirmed_bookings': confirmed_bookings,
        'completed_bookings': completed_bookings,
        'cancelled_bookings': cancelled_bookings,
    }

    return render(
        request,
        'accounts/booking_management.html',
        context
    )


# =========================
# ADMIN CUSTOMER MANAGEMENT
# =========================

@staff_member_required(login_url='/accounts/login/')
def customer_management(request):

    customers = User.objects.filter(
        is_staff=False
    ).order_by('username')

    customer_data = []

    for customer in customers:

        booking_count = Booking.objects.filter(
            customer=customer
        ).count()

        album_count = Album.objects.filter(
            customer=customer
        ).count()

        customer_data.append({
            'customer': customer,
            'booking_count': booking_count,
            'album_count': album_count,
        })

    total_customers = customers.count()

    total_customer_bookings = Booking.objects.filter(
        customer__is_staff=False
    ).count()

    total_customer_albums = Album.objects.filter(
        customer__is_staff=False
    ).count()

    context = {
        'customer_data': customer_data,
        'total_customers': total_customers,
        'total_customer_bookings': total_customer_bookings,
        'total_customer_albums': total_customer_albums,
    }

    return render(
        request,
        'accounts/customer_management.html',
        context
    )


# =========================
# ADMIN ALBUM MANAGEMENT
# =========================

@staff_member_required(login_url='/accounts/login/')
def album_management(request):

    # =========================
    # CREATE NEW ALBUM
    # =========================

    if request.method == 'POST':

        customer_id = request.POST.get('customer')
        title = request.POST.get('title')
        description = request.POST.get('description')

        customer = get_object_or_404(
            User,
            id=customer_id,
            is_staff=False
        )

        if title:

            Album.objects.create(
                customer=customer,
                title=title,
                description=description
            )

        return redirect('album_management')


    # =========================
    # DISPLAY ALBUMS
    # =========================

    albums = Album.objects.select_related(
        'customer'
    ).prefetch_related(
        'photos'
    ).order_by(
        '-created_at'
    )


    # =========================
    # ALBUM STATISTICS
    # =========================

    total_albums = Album.objects.count()

    customer_albums = Album.objects.filter(
        customer__is_staff=False
    ).count()

    total_photos = Photo.objects.count()

    recent_albums = Album.objects.filter(
        created_at__isnull=False
    ).count()


    # =========================
    # CUSTOMER LIST
    # =========================

    customers = User.objects.filter(
        is_staff=False
    ).order_by(
        'username'
    )


    # =========================
    # CONTEXT
    # =========================

    context = {
        'albums': albums,
        'total_albums': total_albums,
        'customer_albums': customer_albums,
        'total_photos': total_photos,
        'recent_albums': recent_albums,
        'customers': customers,
    }


    return render(
        request,
        'accounts/album_management.html',
        context
    )


# =========================
# MY PHOTOS
# =========================

@login_required(login_url='/accounts/login/')
def my_photos(request):

    photos = Photo.objects.filter(
        album__customer=request.user
    ).select_related(
        'album'
    ).order_by(
        '-uploaded_at'
    )

    return render(
        request,
        'accounts/my_photos.html',
        {
            'photos': photos
        }
    )


# =========================
# ADMIN PHOTO MANAGEMENT
# =========================

@staff_member_required(login_url='/accounts/login/')
def photo_management(request):

    if request.method == 'POST':

        form = PhotoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect('photo_management')

    else:

        form = PhotoForm()

    photos = Photo.objects.select_related(
        'album',
        'album__customer'
    ).order_by(
        '-uploaded_at'
    )

    total_photos = Photo.objects.count()

    total_albums = Album.objects.count()

    context = {
        'photos': photos,
        'total_photos': total_photos,
        'total_albums': total_albums,
        'form': form,
    }

    return render(
        request,
        'accounts/photo_management.html',
        context
    )


# =========================
# ADMIN DELETE PHOTO
# =========================

@staff_member_required(login_url='/accounts/login/')
def delete_photo(request, photo_id):

    if request.method == 'POST':

        photo = get_object_or_404(
            Photo,
            id=photo_id
        )

        photo.delete()

    return redirect('photo_management')


# =========================
# ADMIN CUSTOMER DETAILS
# =========================

@staff_member_required(login_url='/accounts/login/')
def customer_detail(request, customer_id):

    customer = get_object_or_404(
        User,
        id=customer_id,
        is_staff=False
    )

    bookings = Booking.objects.filter(
        customer=customer
    ).order_by(
        '-booking_date',
        '-booking_time'
    )

    albums = Album.objects.filter(
        customer=customer
    ).prefetch_related(
        'photos'
    ).order_by(
        '-created_at'
    )

    total_bookings = bookings.count()

    total_albums = albums.count()

    total_photos = Photo.objects.filter(
        album__customer=customer
    ).count()

    context = {
        'customer': customer,
        'bookings': bookings,
        'albums': albums,
        'total_bookings': total_bookings,
        'total_albums': total_albums,
        'total_photos': total_photos,
    }

    return render(
        request,
        'accounts/customer_detail.html',
        context
    )


# =========================
# ADMIN BOOKING DETAILS
# =========================

@staff_member_required(login_url='/accounts/login/')
def booking_detail(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id
    )

    context = {
        'booking': booking,
    }

    return render(
        request,
        'accounts/booking_detail.html',
        context
    )


# =========================
# ADMIN UPDATE BOOKING STATUS
# =========================

@staff_member_required(login_url='/accounts/login/')
def update_booking_status(request, booking_id, status):

    booking = get_object_or_404(
        Booking,
        id=booking_id
    )

    if request.method == 'POST':

        if status in [
            'Pending',
            'Confirmed',
            'Completed',
            'Cancelled'
        ]:

            old_status = booking.status

            booking.status = status

            booking.save()

            # Create notification only when status changes

            if old_status != status:

                if status == 'Confirmed':

                    Notification.objects.create(
                        customer=booking.customer,
                        title='Booking Confirmed',
                        message=(
                            f'Your {booking.service} booking '
                            f'for {booking.booking_date.strftime("%d %b %Y")} '
                            f'at {booking.booking_time.strftime("%I:%M %p")} '
                            f'has been confirmed by Smart Studio.'
                        )
                    )

                elif status == 'Completed':

                    Notification.objects.create(
                        customer=booking.customer,
                        title='Booking Completed',
                        message=(
                            f'Your {booking.service} photography session '
                            f'has been marked as completed.'
                        )
                    )

                elif status == 'Cancelled':

                    Notification.objects.create(
                        customer=booking.customer,
                        title='Booking Cancelled',
                        message=(
                            f'Your {booking.service} booking '
                            f'has been cancelled by Smart Studio.'
                        )
                    )

                elif status == 'Pending':

                    Notification.objects.create(
                        customer=booking.customer,
                        title='Booking Pending',
                        message=(
                            f'Your {booking.service} booking '
                            f'is currently waiting for confirmation.'
                        )
                    )

    return redirect(
        'booking_detail',
        booking_id=booking.id
    )

