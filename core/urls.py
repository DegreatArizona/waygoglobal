from django.urls import path
from django.views.generic import TemplateView
from django.contrib.sitemaps.views import sitemap
from . import views
from .sitemaps import sitemaps
handler404 = "core.views.nf"
urlpatterns = [
 path("", views.home, name="home"), path("about/", views.about, name="about"), path("services/", views.services, name="services"),
 path("services/<slug:slug>/", views.detail, name="detail"),
 path("contact/", views.enquiry, {"page": "contact"}, name="contact"), path("enquiry/", views.enquiry, {"page": "enquiry"}, name="enquiry"),
 path("legal/<slug:slug>/", views.legal, name="legal"),
 path("products/", views.products, name="products"), path("products/<slug:slug>/", views.product, name="product"),
 path("blog/", views.blog, name="blog"), path("blog/<slug:slug>/", views.post, name="post"),
 path("ebooks/", views.ebooks, name="ebooks"), path("faq/", views.faq, name="faq"), path("global-reach/", views.reach, name="reach"),
 path("partners/", views.partners, name="partners"), path("testimonials/", views.testimonials, name="testimonials"),
 path("careers/", views.careers, name="careers"), path("careers/apply/", views.apply, name="apply"), path("careers/<slug:slug>/", views.apply, name="job"),
 path("subscribe/", views.subscribe, name="subscribe"),
 path("sw.enot.js", TemplateView.as_view(template_name="sw.enot.js", content_type="application/javascript")),
 path("robots.txt", TemplateView.as_view(template_name="robots.txt", content_type="text/plain")),
 path("google3230673169f36f78.html", TemplateView.as_view(template_name="google3230673169f36f78.html", content_type="text/html")),
 path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"), path("robots.txt", views.robots),
]
