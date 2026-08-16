from django.core.management.base import BaseCommand
from core.models import Destination, Partner, SiteSettings


class Command(BaseCommand):
    help = 'Sets up initial data for WayGo Global'

    def handle(self, *args, **options):
        self.stdout.write('Setting up initial data...')

        # Create or update site settings
        site_settings, created = SiteSettings.objects.get_or_create(
            id=1,
            defaults={
                'site_title': 'WayGo Global Limited',
                'tagline': 'Your Way to the World',
                'email': 'info@wagoglobal.com',
                'phone': '+1 (680) 294-0334',
                'address': '123 Travel Street, New York, NY 10001',
                'description': 'Premium travel agency offering curated tours, visa services, and travel experiences worldwide.',
                'facebook_url': 'https://facebook.com/wagoglobal',
                'instagram_url': 'https://instagram.com/wagoglobal',
                'twitter_url': 'https://x.com/wagoglobal',
                'opening_hours': '9:00 AM - 6:00 PM (Monday - Friday)',
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS('Created site settings'))
        else:
            self.stdout.write(self.style.WARNING('Site settings already exist'))

        # Create sample destinations
        destinations_data = [
            {
                'name': 'Paris, France',
                'country': 'France',
                'continent': 'europe',
                'description': 'The City of Light offers iconic landmarks, world-class museums, and romantic atmosphere.',
                'best_time_to_visit': 'April - June, September - October',
                'visa_required': True,
                'estimated_cost': '$2,000 - $4,000',
                'is_featured': True,
            },
            {
                'name': 'Tokyo, Japan',
                'country': 'Japan',
                'continent': 'asia',
                'description': 'Experience the blend of ancient traditions and cutting-edge technology in Japan\'s vibrant capital.',
                'best_time_to_visit': 'March - May, September - November',
                'visa_required': True,
                'estimated_cost': '$2,500 - $4,500',
                'is_featured': True,
            },
            {
                'name': 'Dubai, UAE',
                'country': 'United Arab Emirates',
                'continent': 'asia',
                'description': 'Luxury shopping, stunning architecture, and desert adventures await in this modern oasis.',
                'best_time_to_visit': 'October - April',
                'visa_required': False,
                'estimated_cost': '$1,500 - $3,000',
                'is_featured': True,
            },
        ]

        for dest_data in destinations_data:
            dest_data['slug'] = dest_data['name'].lower().replace(', ', '-').replace(' ', '-')
            destination, created = Destination.objects.get_or_create(
                slug=dest_data['slug'],
                defaults=dest_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created destination: {destination.name}'))

        # Create sample partners
        partners_data = [
            {'name': 'Emirates Airlines', 'category': 'airline'},
            {'name': 'Hilton Hotels', 'category': 'hotel'},
            {'name': 'AXA Travel Insurance', 'category': 'insurance'},
        ]

        for partner_data in partners_data:
            partner, created = Partner.objects.get_or_create(
                name=partner_data['name'],
                defaults=partner_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created partner: {partner.name}'))

        self.stdout.write(self.style.SUCCESS('Initial data setup complete!'))
