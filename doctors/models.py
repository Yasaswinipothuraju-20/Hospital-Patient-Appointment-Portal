from django.db import models


class Doctor(models.Model):

    DEPARTMENTS = [
        ('CARDIO', 'Cardiology'),
        ('PEDIA', 'Pediatrics'),
        ('ORTHO', 'Orthopedics'),
        ('NEURO', 'Neurology'),
    ]

    name = models.CharField(max_length=100)
    department = models.CharField(
        max_length=10,
        choices=DEPARTMENTS
    )
    specialization = models.CharField(max_length=150)
    consultation_fee = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )
    available_days = models.CharField(
        max_length=100,
        default="Mon - Fri"
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.get_department_display()})"