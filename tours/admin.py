from django.contrib import admin
from .models import TourPackage, VisaService


@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'duration_days', 'price', 'is_featured', 'is_active')
    list_filter = ('destination', 'difficulty_level', 'is_featured', 'is_active')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Basic Info', {'fields': ('title', 'slug', 'destination', 'description')}),
        ('Details', {'fields': ('duration_days', 'difficulty_level', 'group_size', 'price')}),
        ('Content', {'fields': ('image', 'included', 'not_included', 'itinerary')}),
        ('Status', {'fields': ('is_featured', 'is_active')}),
    )


@admin.register(VisaService)
class VisaServiceAdmin(admin.ModelAdmin):
    list_display = ('country', 'processing_time', 'price', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('country', 'description')
    prepopulated_fields = {'slug': ('country',)}
    fieldsets = (
        ('Basic Info', {'fields': ('country', 'slug', 'description')}),
        ('Requirements', {'fields': ('requirements', 'documents_required', 'validity')}),
        ('Pricing & Processing', {'fields': ('price', 'processing_time')}),
        ('FAQ', {'fields': ('faq',)}),
        ('Status', {'fields': ('is_active',)}),
    )
