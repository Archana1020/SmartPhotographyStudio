from django import forms
from .models import Booking, Photo


class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking
        fields = [
            'service',
            'booking_date',
            'booking_time',
            'location',
            'package',
            'notes',
        ]

        widgets = {
            'booking_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'booking_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),

            'location': forms.TextInput(
                attrs={
                    'placeholder': 'Enter photography location'
                }
            ),

            'package': forms.TextInput(
                attrs={
                    'placeholder': 'Example: Premium Package'
                }
            ),

            'notes': forms.Textarea(
                attrs={
                    'placeholder': 'Any special requirements?',
                    'rows': 4
                }
            ),
        }


class PhotoForm(forms.ModelForm):

    class Meta:
        model = Photo

        fields = [
            'album',
            'image',
            'caption',
        ]

        widgets = {
            'caption': forms.TextInput(
                attrs={
                    'placeholder': 'Enter photo caption'
                }
            ),
        }