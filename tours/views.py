from django.shortcuts import render
from .models import TourPackage, VisaService


def tour_list(request):
    """Tour packages listing"""
    tours = TourPackage.objects.filter(is_active=True).all()
    context = {'tours': tours}
    return render(request, 'pages/tours.html', context)


def tour_detail(request, slug):
    """Tour package detail"""
    tour = TourPackage.objects.get(slug=slug)
    similar_tours = TourPackage.objects.filter(destination=tour.destination).exclude(slug=slug)[:3]
    context = {
        'tour': tour,
        'similar_tours': similar_tours,
    }
    return render(request, 'pages/tour_detail.html', context)


def visa_services(request):
    """Visa services listing"""
    visa_services_list = VisaService.objects.filter(is_active=True).all()
    context = {'visa_services': visa_services_list}
    return render(request, 'pages/visa_services.html', context)


def visa_detail(request, slug):
    """Visa service detail"""
    visa = VisaService.objects.get(slug=slug)
    context = {'visa': visa}
    return render(request, 'pages/visa_detail.html', context)
