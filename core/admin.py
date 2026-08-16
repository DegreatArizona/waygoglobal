from django.contrib import admin
from .models import Destination, Partner, Testimonial, SiteSettings


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'continent', 'is_featured', 'created_at')
    list_filter = ('continent', 'is_featured', 'visa_required')
    search_fields = ('name', 'country', 'description')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'rating', 'is_featured', 'created_at')
    list_filter = ('rating', 'is_featured', 'created_at')
    search_fields = ('name', 'destination', 'message')


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('site_title', 'email', 'phone')
    fieldsets = (
        ('General', {'fields': ('site_title', 'name', 'tagline', 'site_domain', 'site_url', 'logo', 'description')}),
        ('Contact', {'fields': ('email', 'phone', 'whatsapp', 'address')}),
        ('Social Media', {
            'fields': ('facebook_url', 'instagram_url', 'threads_url', 'tiktok_url', 'twitter_url', 'linkedin_url', 'youtube_url')
        }),
        ('Business Hours', {'fields': ('opening_hours',)}),
    )

from django.contrib import admin
from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "email",
        "subject",
        "is_read",
        "created_at",
    )

    list_filter = (
        "is_read",
        "created_at",
    )

    search_fields = (
        "full_name",
        "email",
        "subject",
    )

    readonly_fields = (
        "created_at",
    )