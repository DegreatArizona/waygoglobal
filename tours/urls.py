from django.urls import path
from . import views

urlpatterns = [
    path('tours/', views.tour_list, name='tours'),
    path('tour/<slug:slug>/', views.tour_detail, name='tour_detail'),
    path('visa-services/', views.visa_services, name='visa_services'),
    path('visa/<slug:slug>/', views.visa_detail, name='visa_detail'),
]
