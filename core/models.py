from django.db import models
from cloudinary.models import CloudinaryField


class SiteSettings(models.Model):
    """Global site settings"""
    site_title = models.CharField(max_length=255, default="WayGo Global Travel & Tours")
    name = models.CharField(max_length=255, default="WayGo")
    tagline = models.CharField(max_length=255, default="Your Way to the World")
    site_domain = models.CharField(max_length=255, default="waygoglobal.com")
    site_url = models.URLField(default="https://waygoglobal.com")
    email = models.EmailField()
    phone = models.CharField(max_length=20, help_text="Include country code, e.g., +234 for Nigeria")
    logo = CloudinaryField('Logo', blank=True, null=True)
    whatsapp = models.CharField(max_length=20, blank=True, null=True, help_text="Include country code, e.g., +234 for Nigeria")
    address = models.TextField()
    description = models.TextField()
    facebook_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    threads_url = models.URLField(blank=True, null=True)
    tiktok_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    youtube_url = models.URLField(blank=True, null=True)
    opening_hours = models.CharField(max_length=255, default="9:00 AM - 5:00 PM")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_title

class Destination(models.Model):
    """Travel destination model"""
    CONTINENT_CHOICES = [
        ('africa', 'Africa'),
        ('asia', 'Asia'),
        ('europe', 'Europe'),
        ('north_america', 'North America'),
        ('south_america', 'South America'),
        ('oceania', 'Oceania'),
    ]
    
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(unique=True)
    country = models.CharField(max_length=255)
    continent = models.CharField(max_length=50, choices=CONTINENT_CHOICES)
    description = models.TextField()
    image = CloudinaryField('Destination Image', blank=True, null=True)
    best_time_to_visit = models.CharField(max_length=255)
    visa_required = models.BooleanField(default=False)
    estimated_cost = models.CharField(max_length=255, help_text="e.g., $1,500 - $3,000")
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = "Destinations"
    
    def __str__(self):
        return f"{self.name}, {self.country}"


class Partner(models.Model):
    """Travel partner/airline/hotel partner"""
    name = models.CharField(max_length=255)
    logo = CloudinaryField('Partner Logo', blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    category = models.CharField(
        max_length=50,
        choices=[
            ('airline', 'Airline'),
            ('hotel', 'Hotel'),
            ('insurance', 'Insurance'),
            ('tour_operator', 'Tour Operator'),
            ('other', 'Other'),
        ]
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Testimonial(models.Model):
    """Customer testimonials"""
    name = models.CharField(max_length=255)
    email = models.EmailField()
    image = CloudinaryField('Testimonial Image', blank=True, null=True)
    destination = models.CharField(max_length=255)
    message = models.TextField()
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.destination}"

class ContactMessage(models.Model):
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20, blank=True, null=True, help_text="Include country code, e.g., +234 for Nigeria")
    email = models.EmailField()
    country = models.CharField(max_length=100, blank=True, null=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"{self.full_name} - {self.subject}"