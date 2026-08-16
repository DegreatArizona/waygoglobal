from django.shortcuts import render, redirect
from django.contrib import messages
from .models import FlightRequest, HotelRequest, VisaApplication, TourBooking


def flight_booking(request):
    """Flight booking request form"""
    if request.method == 'POST':
        flight = FlightRequest(
            trip_type=request.POST.get('trip_type'),
            from_location=request.POST.get('from_location'),
            to_location=request.POST.get('to_location'),
            departure_date=request.POST.get('departure_date'),
            return_date=request.POST.get('return_date'),
            passengers=request.POST.get('passengers'),
            cabin=request.POST.get('cabin'),
            special_requests=request.POST.get('special_requests'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            user=request.user if request.user.is_authenticated else None,
        )
        flight.save()
        messages.success(request, 'Flight request submitted successfully!')
        return redirect('home')
    
    return render(request, 'pages/flight_booking.html')


def hotel_booking(request):
    """Hotel booking request form"""
    if request.method == 'POST':
        hotel = HotelRequest(
            destination=request.POST.get('destination'),
            check_in=request.POST.get('check_in'),
            check_out=request.POST.get('check_out'),
            guests=request.POST.get('guests'),
            rooms=request.POST.get('rooms'),
            room_type=request.POST.get('room_type'),
            budget=request.POST.get('budget'),
            special_requests=request.POST.get('special_requests'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            user=request.user if request.user.is_authenticated else None,
        )
        hotel.save()
        messages.success(request, 'Hotel request submitted successfully!')
        return redirect('home')
    
    return render(request, 'pages/hotel_booking.html')


def visa_application(request):
    """Visa application form"""
    if request.method == 'POST':
        visa = VisaApplication(
            visa_service_id=request.POST.get('visa_service'),
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            passport_number=request.POST.get('passport_number'),
            date_of_birth=request.POST.get('date_of_birth'),
            user=request.user if request.user.is_authenticated else None,
        )
        visa.save()
        messages.success(request, 'Visa application submitted successfully!')
        return redirect('home')
    
    return render(request, 'pages/visa_application.html')


def tour_booking(request):
    """Tour booking form"""
    if request.method == 'POST':
        from tours.models import TourPackage
        tour = TourBooking(
            tour_package_id=request.POST.get('tour_package'),
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            number_of_people=request.POST.get('number_of_people'),
            travel_date=request.POST.get('travel_date'),
            special_requests=request.POST.get('special_requests'),
            user=request.user if request.user.is_authenticated else None,
        )
        tour_pkg = TourPackage.objects.get(id=request.POST.get('tour_package'))
        tour.total_price = int(request.POST.get('number_of_people')) * tour_pkg.price
        tour.save()
        messages.success(request, 'Tour booking submitted successfully!')
        return redirect('home')
    
    return render(request, 'pages/tour_booking.html')
