from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import BookingForm, PhotoForm


@login_required(login_url='/accounts/login/')
def create_booking(request):

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            booking = form.save(commit=False)

            booking.customer = request.user

            booking.save()

            return redirect('booking_success')

    else:

        form = BookingForm()

    return render(
        request,
        'studio_booking/booking_form.html',
        {'form': form}
    )


def booking_success(request):

    return render(
        request,
        'studio_booking/booking_success.html'
    )


@login_required(login_url='/accounts/login/')
def upload_photo(request):

    print("========== PHOTO UPLOAD VIEW ==========")

    if request.method == 'POST':

        print("POST received")
        print("FILES:", request.FILES)

        form = PhotoForm(
            request.POST,
            request.FILES
        )

        print("FORM VALID:", form.is_valid())

        if form.is_valid():

            photo = form.save()

            print("PHOTO UPLOADED SUCCESSFULLY")
            print("PHOTO ID:", photo.id)
            print("PHOTO FILE:", photo.image.name)
            print("ALBUM:", photo.album.title)

            return redirect('my_albums')

        else:

            print("PHOTO UPLOAD ERROR:")
            print(form.errors)

    else:

        print("GET request received")

        form = PhotoForm()

    return render(
        request,
        'studio_booking/photo_upload.html',
        {'form': form}
    )


