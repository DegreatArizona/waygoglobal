from django.templatetags.static import static
from .models import SiteSettings, Service

def company(request):
    try:
        s = SiteSettings.load()
        nav = list(Service.objects.filter(published=True).values_list("slug", "title"))
    except Exception:
        s, nav = SiteSettings(), []
    return {"SET": s, "WA": s.whatsapp_number, "PHONE": s.phone_display, "NAV": nav, "LOGO": s.logo_url or static("img/logo.jpg")}
