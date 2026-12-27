from django.contrib import admin
from .models import Booking, Album, Photo


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'customer',
        'service',
        'booking_date',
        'booking_time',
        'location',
        'package',
        'status',
    )

    list_filter = (
        'status',
        'service',
        'booking_date',
    )

    search_fields = (
        'customer__username',
        'customer__first_name',
        'customer__last_name',
        'location',
        'package',
    )

    ordering = (
        '-booking_date',
        '-booking_time',
    )

    list_per_page = 10


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'customer',
        'created_at',
    )

    search_fields = (
        'title',
        'customer__username',
        'customer__first_name',
        'customer__last_name',
    )

    ordering = (
        '-created_at',
    )


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):

    list_display = (
        'album',
        'caption',
        'uploaded_at',
    )

    search_fields = (
        'album__title',
        'caption',
    )

    list_filter = (
        'uploaded_at',
    )

    ordering = (
        '-uploaded_at',
    )