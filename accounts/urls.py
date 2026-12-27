from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [

    # =========================
    # CUSTOMER
    # =========================

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'login/',
        views.role_based_login,
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'my-bookings/',
        views.my_bookings,
        name='my_bookings'
    ),

    path(
        'my-albums/',
        views.my_albums,
        name='my_albums'
    ),

    path(
        'my-photos/',
        views.my_photos,
        name='my_photos'
    ),

    path(
        'profile/',
        views.profile,
        name='profile'
    ),

    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),

    path(
        'album/<int:album_id>/',
        views.album_detail,
        name='album_detail'
    ),


    # =========================
    # ADMIN DASHBOARD
    # =========================

    path(
        'admin-dashboard/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'booking-management/',
        views.booking_management,
        name='booking_management'
    ),

    path(
        'booking/<int:booking_id>/',
        views.booking_detail,
        name='booking_detail'
    ),

    path(
        'booking/<int:booking_id>/status/<str:status>/',
        views.update_booking_status,
        name='update_booking_status'
    ),

    path(
        'customer-management/',
        views.customer_management,
        name='customer_management'
    ),

    path(
        'customer/<int:customer_id>/',
        views.customer_detail,
        name='customer_detail'
    ),

    path(
        'album-management/',
        views.album_management,
        name='album_management'
    ),

    path(
        'photo-management/',
        views.photo_management,
        name='photo_management'
    ),

    path(
        'delete-photo/<int:photo_id>/',
        views.delete_photo,
        name='delete_photo'
    ),

]