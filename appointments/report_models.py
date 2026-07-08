from django.db import models
from .models import Appointment


class MedicalReport(models.Model):
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE
    )

    diagnosis = models.TextField()

    prescription = models.TextField()

    report_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Report - {self.appointment}"