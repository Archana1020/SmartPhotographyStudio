from django.urls import path
from . import views

urlpatterns = [
    path(
        'book/',
        views.create_booking,
        name='create_booking'
    ),

    path(
        'success/',
        views.booking_success,
        name='booking_success'
    ),

    path(
        'upload-photo/',
        views.upload_photo,
        name='upload_photo'
    ),
]