from django.shortcuts import render, redirect
from .forms import AppointmentForm
from django.contrib import messages
from .models import Appointment


def book_appointment(request):

    if request.method == "POST":

        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
    request,
    "Appointment booked successfully."
)
            return redirect("appointment_history")

    else:
        form = AppointmentForm()

    return render(
        request,
        "appointments/appointment_form.html",
        {
            "form": form
        }
    )

def appointment_history(request):
    appointments = Appointment.objects.all().order_by("-appointment_date")

    return render(
        request,
        "appointments/appointment_history.html",
        {
            "appointments": appointments
        }
    )