from django.db import models
from tours.models import TourPackage, VisaService


class FlightRequest(models.Model):
    """Flight booking request"""
    TRIP_TYPE_CHOICES = [
        ('round_trip', 'Round Trip'),
        ('one_way', 'One Way'),
        ('multi_city', 'Multi-City'),
    ]
    CABIN_CHOICES = [
        ('economy', 'Economy'),
        ('business', 'Business'),
        ('first', 'First Class'),
    ]
    
    user = models.ForeignKey('accounts.UserProfile', on_delete=models.CASCADE, related_name='flight_requests', null=True, blank=True)
    trip_type = models.CharField(max_length=20, choices=TRIP_TYPE_CHOICES)
    from_location = models.CharField(max_length=255)
    to_location = models.CharField(max_length=255)
    departure_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    passengers = models.IntegerField()
    cabin = models.CharField(max_length=20, choices=CABIN_CHOICES)
    special_requests = models.TextField(blank=True, null=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('contacted', 'Contacted'), ('booked', 'Booked')],
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Flight: {self.from_location} → {self.to_location}"


class HotelRequest(models.Model):
    """Hotel booking request"""
    ROOM_TYPE_CHOICES = [
        ('single', 'Single'),
        ('double', 'Double'),
        ('suite', 'Suite'),
    ]
    
    user = models.ForeignKey('accounts.UserProfile', on_delete=models.CASCADE, related_name='hotel_requests', null=True, blank=True)
    destination = models.CharField(max_length=255)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.IntegerField()
    rooms = models.IntegerField(default=1)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES)
    budget = models.CharField(max_length=255)
    special_requests = models.TextField(blank=True, null=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('contacted', 'Contacted'), ('booked', 'Booked')],
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Hotel: {self.destination}"


class VisaApplication(models.Model):
    """Visa application"""
    user = models.ForeignKey('accounts.UserProfile', on_delete=models.CASCADE, related_name='visa_applications', null=True, blank=True)
    visa_service = models.ForeignKey(VisaService, on_delete=models.CASCADE, related_name='applications')
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    passport_number = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    documents = models.TextField(help_text="JSON array of document paths")
    application_date = models.DateField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('submitted', 'Submitted'),
            ('processing', 'Processing'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
        ],
        default='submitted'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.full_name} - {self.visa_service.country} Visa"


class TourBooking(models.Model):
    """Tour booking"""
    user = models.ForeignKey('accounts.UserProfile', on_delete=models.CASCADE, related_name='tour_bookings', null=True, blank=True)
    tour_package = models.ForeignKey(TourPackage, on_delete=models.CASCADE, related_name='bookings')
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    number_of_people = models.IntegerField()
    travel_date = models.DateField()
    special_requests = models.TextField(blank=True, null=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('confirmed', 'Confirmed'),
            ('completed', 'Completed'),
            ('cancelled', 'Cancelled'),
        ],
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.full_name} - {self.tour_package.title}"
