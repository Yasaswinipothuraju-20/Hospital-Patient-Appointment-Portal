from django import forms
from datetime import date
from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment
        fields = [
            "patient",
            "doctor",
            "appointment_date",
            "time_slot",
            "reason",
        ]

        widgets = {
            "patient": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "doctor": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),

            "appointment_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control"
                }
            ),

            "time_slot": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Example: 10:00 AM"
                }
            ),

            "reason": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Enter the reason for your appointment"
                }
            ),
        }

    def clean_appointment_date(self):
        appointment_date = self.cleaned_data.get("appointment_date")

        if appointment_date < date.today():
            raise forms.ValidationError(
                "Past dates are not allowed."
            )

        return appointment_date