from django.urls import path
from . import views

urlpatterns = [
    path('', views.appointment_history, name='appointments'),
    path('book/', views.book_appointment, name='book_appointment'),
    path('history/', views.appointment_history, name='appointment_history'),
]