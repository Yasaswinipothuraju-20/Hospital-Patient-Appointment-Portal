from django.shortcuts import render
from .models import Doctor


def doctor_list(request):

    department = request.GET.get("department", "")
    search = request.GET.get("search", "")

    doctors = Doctor.objects.filter(is_active=True)

    if department:
        doctors = doctors.filter(department=department)

    if search:
        doctors = doctors.filter(name__icontains=search)

    context = {
        "doctors": doctors,
        "departments": Doctor.DEPARTMENTS,
        "selected_department": department,
        "search": search,
    }

    return render(
        request,
        "doctors/doctor_list.html",
        context
    )