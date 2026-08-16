# WayGo Global - Premium Travel & Tourism Website

A comprehensive Django-based travel agency website featuring destinations, tour packages, visa services, and booking management.

## Features

- **Destinations & Tours**: Browse and filter travel destinations and curated tour packages
- **Booking System**: Request flights, hotels, visa services, and tour bookings
- **Blog**: Travel guides, tips, and inspiration articles
- **User Dashboard**: Track bookings, visa applications, and travel history
- **Admin Panel**: Manage destinations, tours, bookings, and content
- **Testimonials**: Customer reviews and experiences
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Premium UI**: Built with Tailwind CSS using Navy (#0B3D91) and Gold (#F5A623) brand colors

## Project Structure

```
wago/
├── core/              # Main app: destinations, settings, pages
├── tours/             # Tour packages and visa services
├── bookings/          # Flight, hotel, visa, tour bookings
├── blog/              # Blog posts and comments
├── accounts/          # User authentication and dashboard
├── templates/         # HTML templates
│   ├── pages/         # Page templates
│   ├── auth/          # Authentication templates
│   ├── dashboard/     # Dashboard templates
│   ├── includes/      # Reusable components
│   └── errors/        # Error pages
├── static/            # CSS, JavaScript, images
└── media/             # User uploaded files
```

## Installation

### Prerequisites
- Python 3.8+
- pip or poetry

### Setup

1. **Create and activate virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Create environment file** (`.env`):
   ```
   DEBUG=True
   SECRET_KEY=your-secret-key-here
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files**:
   ```bash
   python manage.py collectstatic --noinput
   ```

7. **Run development server**:
   ```bash
   python manage.py runserver
   ```

Visit `http://localhost:8000/` to see the site, and `http://localhost:8000/admin/` to access the admin panel.

## Models

### Core App
- **Destination**: Travel destinations with details, images, and visa requirements
- **Partner**: Airline, hotel, and insurance partners
- **Testimonial**: Customer reviews and ratings
- **SiteSettings**: Global site configuration and social links

### Tours App
- **TourPackage**: Curated tour packages with itineraries and pricing
- **VisaService**: Visa processing services by country

### Bookings App
- **FlightRequest**: Flight booking inquiries
- **HotelRequest**: Hotel booking requests
- **VisaApplication**: Visa application tracking
- **TourBooking**: Tour package bookings

### Blog App
- **BlogPost**: Travel articles and guides
- **BlogCategory**: Blog post categories
- **BlogComment**: Reader comments on posts

## Pages

### Public Pages
- Home (`/`)
- Destinations (`/destinations/`)
- Destination Detail (`/destinations/<slug>/`)
- Tours (`/tours/`)
- Tour Detail (`/tours/<slug>/`)
- Visa Services (`/visa-services/`)
- Blog (`/blog/`)
- FAQ (`/faq/`)
- About (`/about/`)
- Contact (`/contact/`)
- Testimonials (`/testimonials/`)
- Services (`/services/`)
- Gallery (`/gallery/`)

### Booking Pages
- Flight Booking (`/bookings/flight/`)
- Hotel Booking (`/bookings/hotel/`)
- Visa Application (`/bookings/visa/`)
- Tour Booking (`/bookings/tour/`)

### Account Pages
- Register (`/auth/register/`)
- Login (`/auth/login/`)
- Dashboard (`/dashboard/`)

### Policy Pages
- Privacy Policy (`/privacy/`)
- Terms of Service (`/terms/`)
- Refund Policy (`/refund/`)

## Styling

The site uses Tailwind CSS with a custom color scheme:
- **Primary**: Navy Blue (#0B3D91)
- **Accent**: Gold (#F5A623)
- **Neutral**: White, grays, and blacks

All styling is defined in `static/css/style.css` with responsive mobile-first design.

## Admin Panel

Access the admin panel at `/admin/` with your superuser credentials to:
- Add and manage destinations
- Create tour packages
- Manage visa services
- Review and process bookings
- Manage blog posts and comments
- Configure site settings

## Development

### Creating a Django App
```bash
python manage.py startapp app_name
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Loading Sample Data
Add sample destinations, tours, and partners through the admin panel.

## Deployment

For production deployment:

1. Update `DEBUG=False` in settings
2. Set a strong `SECRET_KEY`
3. Configure `ALLOWED_HOSTS` with your domain
4. Set up a database (PostgreSQL recommended)
5. Configure static file serving with WhiteNoise or a CDN
6. Use Gunicorn as the application server
7. Set up an SSL certificate

## License

Proprietary - WayGo Global Limited

## Support

For issues or questions, contact support@wagoglobal.com
