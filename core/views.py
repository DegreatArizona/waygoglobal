from django import forms
from django.conf import settings
from django.core.mail import send_mail
from django.http import Http404, HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .data import CHOICES, SLUGMAP

def _email_to():
    return SiteSettings.load().enquiry_email or settings.ENQUIRY_TO
def _notify(subject, body):
    to = _email_to()
    if to: send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [to], fail_silently=True)
def _hp(f): return not f.cleaned_data.get("website")

class HP(forms.Form): website = forms.CharField(required=False, widget=forms.HiddenInput)
class EnquiryForm(HP):
    service = forms.ChoiceField(choices=CHOICES); name = forms.CharField(max_length=100); email = forms.EmailField(); phone = forms.CharField(max_length=30)
    country = forms.CharField(max_length=60); destination = forms.CharField(max_length=80, required=False)
    details = forms.CharField(widget=forms.Textarea(attrs={"rows": 5}), max_length=3000)
class TestimonialForm(HP):
    name = forms.CharField(max_length=100); role = forms.CharField(max_length=120, required=False, label="Role / company"); country = forms.CharField(max_length=60, required=False)
    rating = forms.ChoiceField(choices=[(i, f"{i} stars") for i in (5, 4, 3, 2, 1)]); quote = forms.CharField(widget=forms.Textarea(attrs={"rows": 4}), max_length=1000, label="Your experience")
class ApplyForm(HP):
    name = forms.CharField(max_length=100); email = forms.EmailField(); phone = forms.CharField(max_length=30)
    cv_link = forms.URLField(required=False, label="Link to CV / portfolio"); message = forms.CharField(widget=forms.Textarea(attrs={"rows": 5}), max_length=3000, label="Why are you a good fit?")

def home(request):
    items = HomeItem.objects.filter(published=True)
    return render(request, "templates/home.html", {"services": Service.objects.filter(published=True), "why": items.filter(kind="why"), "steps": items.filter(kind="step"), "stats": items.filter(kind="stat"),
      "testimonials": Testimonial.objects.filter(published=True, featured=True)[:3], "partners": Partner.objects.filter(published=True)[:6], "posts": Post.objects.filter(published=True)[:3]})
def about(request): return render(request, "templates/about.html")
def services(request): return render(request, "templates/services.html", {"services": Service.objects.filter(published=True)})
def detail(request, slug): return render(request, "templates/detail.html", {"s": get_object_or_404(Service, slug=slug, published=True), "slug": slug})
def legal(request, slug):
    if slug not in ("privacy", "terms"): raise Http404
    s = SiteSettings.load()
    return render(request, "templates/legal.html", {"slug": slug, "text": s.privacy_text if slug == "privacy" else s.terms_text})

def enquiry(request, page):
    sent = request.GET.get("sent") == "1"
    if request.method == "POST":
        f = EnquiryForm(request.POST)
        if f.is_valid() and _hp(f):
            d = {k: v for k, v in f.cleaned_data.items() if k != "website"}
            Enquiry.objects.create(**d)
            _notify(f"New WayGo enquiry: {d['service']}", "\n".join(f"{k}: {v}" for k, v in d.items()))
            return redirect(request.path + "?sent=1")
    else:
        pr = Product.objects.filter(slug=request.GET.get("product", "")).first()
        f = EnquiryForm(initial={"service": SLUGMAP.get(request.GET.get("service", ""), ""), "details": f"Product enquiry: {pr.name}\n" if pr else ""})
    return render(request, "templates/enquiry.html", {"form": f, "sent": sent, "page": page})

def products(request):
    ps = Product.objects.filter(published=True)
    return render(request, "templates/products.html", {"products": ps, "cats": list(dict.fromkeys(p.category for p in ps))})
def product(request, slug):
    p = get_object_or_404(Product, slug=slug, published=True)
    return render(request, "templates/product.html", {"p": p, "others": Product.objects.filter(published=True).exclude(pk=p.pk)[:3]})
def blog(request): return render(request, "templates/blog.html", {"posts": Post.objects.filter(published=True)})
def post(request, slug):
    p = get_object_or_404(Post, slug=slug, published=True)
    return render(request, "templates/post.html", {"p": p, "others": Post.objects.filter(published=True).exclude(pk=p.pk)[:3]})
def ebooks(request): return render(request, "templates/ebooks.html", {"ebooks": Ebook.objects.filter(published=True)})
def faq(request):
    g = {}
    for q in FAQ.objects.filter(published=True): g.setdefault(q.group, []).append(q)
    return render(request, "templates/faq.html", {"faqs": list(g.items())})
def reach(request): return render(request, "templates/reach.html", {"regions": Region.objects.filter(published=True)})
def partners(request): return render(request, "templates/partners.html", {"partners": Partner.objects.filter(published=True)})

def testimonials(request):
    sent = request.GET.get("sent") == "1"
    if request.method == "POST":
        f = TestimonialForm(request.POST)
        if f.is_valid() and _hp(f):
            d = {k: v for k, v in f.cleaned_data.items() if k != "website"}
            Testimonial.objects.create(published=False, **d)
            _notify("New testimonial awaiting approval", "\n".join(f"{k}: {v}" for k, v in d.items()))
            return redirect(request.path + "?sent=1")
    else: f = TestimonialForm()
    return render(request, "templates/testimonials.html", {"items": Testimonial.objects.filter(published=True), "form": f, "sent": sent})

def careers(request): return render(request, "templates/careers.html", {"jobs": Job.objects.filter(published=True)})
def apply(request, slug=None):
    job = get_object_or_404(Job, slug=slug, published=True) if slug else None
    sent = request.GET.get("sent") == "1"
    if request.method == "POST":
        f = ApplyForm(request.POST)
        if f.is_valid() and _hp(f):
            d = {k: v for k, v in f.cleaned_data.items() if k != "website"}
            JobApplication.objects.create(job=job, **d)
            _notify(f"New job application: {job or 'General'}", "\n".join(f"{k}: {v}" for k, v in d.items()))
            return redirect(request.path + "?sent=1")
    else: f = ApplyForm()
    return render(request, "templates/job.html", {"job": job, "form": f, "sent": sent})

def subscribe(request):
    if request.method == "POST":
        e = request.POST.get("email", "").strip()
        if "@" in e and not request.POST.get("website"): Subscriber.objects.get_or_create(email=e[:254])
    return redirect("/?subscribed=1")
def robots(request):
    return HttpResponse("User-agent: *\nAllow: /\nDisallow: /" + settings.ADMIN_URL + "\nSitemap: " + request.build_absolute_uri("/sitemap.xml") + "\n", content_type="text/plain")
def nf(request, exception): return render(request, "404.html", status=404)
