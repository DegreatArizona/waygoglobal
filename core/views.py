from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from .models import Destination, Partner, Testimonial, SiteSettings
from tours.models import TourPackage
from .forms import ContactForm
from django.contrib import messages


def home(request):
    """Home page view"""
    context = {
        'featured_destinations': Destination.objects.filter(is_featured=True)[:6],
        'popular_tours': TourPackage.objects.filter(is_featured=True)[:6],
        'testimonials': Testimonial.objects.filter(is_featured=True)[:4],
        'partners': Partner.objects.filter(is_active=True),
    }
    return render(request, 'pages/home.html', context)


def destinations(request):
    """Destinations listing page"""
    destinations_list = Destination.objects.all()
    context = {
        'destinations': destinations_list,
    }
    return render(request, 'pages/destinations.html', context)


def destination_detail(request, slug):
    """Destination detail page"""
    destination = Destination.objects.get(slug=slug)
    related_tours = destination.tour_packages.all()[:4]
    context = {
        'destination': destination,
        'related_tours': related_tours,
    }
    return render(request, 'pages/destination_detail.html', context)


def about(request):
    """About page"""
    return render(request, 'pages/about.html')


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your message has been sent successfully. We'll get back to you shortly."
            )
            return redirect("contact")  
    else:
        form = ContactForm()

    return render(
        request,
        "pages/contact.html",
        {
            "form": form
        }
    )


def privacy(request):
    """Privacy policy page"""
    return render(request, 'pages/privacy.html')


def terms(request):
    """Terms and conditions page"""
    return render(request, 'pages/terms.html')


def refund(request):
    """Refund policy page"""
    return render(request, 'pages/refund.html')


def travel_insurance(request):
    """Travel insurance page"""
    return render(request, 'pages/travel_insurance.html')


def faq_view(request):
    """FAQ page"""
    return render(request, 'pages/faq.html')


def services(request):
    """Services overview page"""
    return render(request, 'pages/services.html')


def not_found(request, exception=None):
    """404 error page"""
    return render(request, 'pages/404.html', status=404)
