from django.db import models
from django.contrib.auth.models import User


class Booking(models.Model):

    SERVICE_CHOICES = [
        ('Wedding', 'Wedding Photography'),
        ('Birthday', 'Birthday Photography'),
        ('Pre-Wedding', 'Pre-Wedding Photography'),
        ('Baby Shoot', 'Baby Shoot'),
        ('Portrait', 'Portrait Photography'),
        ('Other', 'Other'),
    ]

    customer = models.ForeignKey(User, on_delete=models.CASCADE)

    service = models.CharField(
        max_length=50,
        choices=SERVICE_CHOICES
    )

    booking_date = models.DateField()

    booking_time = models.TimeField()

    location = models.CharField(max_length=200)

    package = models.CharField(max_length=100)

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - {self.service}"