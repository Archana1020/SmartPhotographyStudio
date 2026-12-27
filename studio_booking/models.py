from django.db import models
from django.contrib.auth.models import User


# =========================
# BOOKING MODEL
# =========================

class Booking(models.Model):

    SERVICE_CHOICES = [
        ('Wedding', 'Wedding Photography'),
        ('Birthday', 'Birthday Photography'),
        ('Pre-Wedding', 'Pre-Wedding Photography'),
        ('Baby Shoot', 'Baby Shoot'),
        ('Portrait', 'Portrait Photography'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='studio_bookings'
    )

    service = models.CharField(
        max_length=50,
        choices=SERVICE_CHOICES
    )

    booking_date = models.DateField()

    booking_time = models.TimeField()

    location = models.CharField(
        max_length=200
    )

    package = models.CharField(
        max_length=100
    )

    notes = models.TextField(
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.customer.username} - {self.service}"


# =========================
# ALBUM MODEL
# =========================

class Album(models.Model):

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='albums'
    )

    title = models.CharField(
        max_length=100
    )

    description = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.customer.username} - {self.title}"


# =========================
# PHOTO MODEL
# =========================

class Photo(models.Model):

    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name='photos'
    )

    image = models.ImageField(
        upload_to='album_photos/'
    )

    caption = models.CharField(
        max_length=200,
        blank=True
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.album.title} - Photo"


# =========================
# NOTIFICATION MODEL
# =========================

class Notification(models.Model):

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    title = models.CharField(
        max_length=200
    )

    message = models.TextField()

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.customer.username} - {self.title}"