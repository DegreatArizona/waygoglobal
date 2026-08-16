from django.contrib import admin
from .models import FlightRequest, HotelRequest, VisaApplication, TourBooking


@admin.register(FlightRequest)
class FlightRequestAdmin(admin.ModelAdmin):
    list_display = ('from_location', 'to_location', 'departure_date', 'status', 'created_at')
    list_filter = ('status', 'trip_type', 'cabin', 'created_at')
    search_fields = ('from_location', 'to_location', 'email', 'phone')
    readonly_fields = ('created_at',)


@admin.register(HotelRequest)
class HotelRequestAdmin(admin.ModelAdmin):
    list_display = ('destination', 'check_in', 'check_out', 'guests', 'status', 'created_at')
    list_filter = ('status', 'room_type', 'created_at')
    search_fields = ('destination', 'email', 'phone')
    readonly_fields = ('created_at',)


@admin.register(VisaApplication)
class VisaApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'visa_service', 'status', 'application_date')
    list_filter = ('status', 'visa_service', 'application_date')
    search_fields = ('full_name', 'email', 'passport_number')
    readonly_fields = ('created_at', 'application_date')


@admin.register(TourBooking)
class TourBookingAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'tour_package', 'travel_date', 'number_of_people', 'total_price', 'status')
    list_filter = ('status', 'travel_date', 'created_at')
    search_fields = ('full_name', 'email', 'phone')
    readonly_fields = ('created_at', 'total_price')
