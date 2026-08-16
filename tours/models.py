from django.db import models
from core.models import Destination


class TourPackage(models.Model):
    """Tour package model"""
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='tour_packages')
    description = models.TextField()
    image = models.ImageField(upload_to='tours/')
    duration_days = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    group_size = models.CharField(max_length=100)
    difficulty_level = models.CharField(
        max_length=20,
        choices=[('easy', 'Easy'), ('moderate', 'Moderate'), ('difficult', 'Difficult')]
    )
    included = models.TextField(help_text="What's included in the package")
    not_included = models.TextField(help_text="What's not included", blank=True, null=True)
    itinerary = models.TextField(help_text="Day-by-day itinerary")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class VisaService(models.Model):
    """Visa service model"""
    country = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    requirements = models.TextField()
    processing_time = models.CharField(max_length=255)
    validity = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    documents_required = models.TextField()
    faq = models.TextField(help_text="FAQ in JSON format", blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['country']
        verbose_name_plural = "Visa Services"
    
    def __str__(self):
        return f"{self.country} Visa"
