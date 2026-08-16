from django.urls import path
from . import views

urlpatterns = [
    path('flight-booking/', views.flight_booking, name='flight_booking'),
    path('hotel-booking/', views.hotel_booking, name='hotel_booking'),
    path('visa-application/', views.visa_application, name='visa_application'),
    path('tour-booking/', views.tour_booking, name='tour_booking'),
]
