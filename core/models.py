from django.db import models
from django.utils import timezone

class SiteSettings(models.Model):
    company_name = models.CharField(max_length=120, default="WayGo Global Limited")
    brand_name = models.CharField(max_length=60, default="WayGo Global")
    slogan = models.CharField(max_length=120, default="Your way to the world")
    logo_url = models.URLField(blank=True, help_text="Optional. Leave blank to use the built-in logo.")
    whatsapp_number = models.CharField(max_length=20, default="2348107466823", help_text="Digits only with country code, e.g. 2348107466823")
    phone_display = models.CharField(max_length=30, default="+234 810 746 6823")
    email = models.EmailField(blank=True)
    enquiry_email = models.EmailField(blank=True, help_text="Where new enquiries and applications are emailed.")
    address = models.CharField(max_length=250, blank=True)
    registration_number = models.CharField(max_length=60, blank=True)
    instagram = models.URLField(blank=True, default="https://instagram.com/waygoglobal")
    facebook = models.URLField(blank=True, default="https://facebook.com/waygoglobal")
    x_twitter = models.URLField("X (Twitter)", blank=True, default="https://x.com/waygoglobal")
    linkedin = models.URLField(blank=True, default="https://linkedin.com/company/waygoglobal")
    threads = models.URLField(blank=True, default="https://threads.com/waygoglobal")
    tiktok = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    hero_eyebrow = models.CharField(max_length=80, default="Your way to the world")
    hero_headline = models.CharField(max_length=200, default="Connecting Businesses, People and Opportunities Across Borders")
    hero_text = models.TextField(default="WayGo Global provides international trade, import and export, travel, tourism, visa assistance and global business solutions, from Nigeria to the world.")
    meta_description = models.CharField(max_length=300, default="WayGo Global Limited: international trade, import & export, shipping coordination, visa assistance, travel and tourism, connecting Nigeria to the world.")
    about_intro = models.TextField(default="A Nigerian company with an international business outlook and a commitment to creating opportunities across borders.")
    vision = models.TextField(default="To become a trusted international business partner connecting people, businesses, products and opportunities across countries.")
    mission = models.TextField(default="To simplify international trade, sourcing, logistics, travel and global business connections through professional, accessible and customer-focused services.")
    values = models.TextField(default="Professionalism\nTransparency\nCustomer focus\nReliability\nLong-term relationships", help_text="One value per line.")
    privacy_text = models.TextField(blank=True, default="[PLACEHOLDER – Have this written or reviewed by a qualified legal professional before launch.]")
    terms_text = models.TextField(blank=True, default="[PLACEHOLDER – Have this written or reviewed by a qualified legal professional before launch.]")
    class Meta: verbose_name_plural = "Site settings"
    def __str__(self): return "Site settings"
    @property
    def value_list(self): return [v.strip() for v in self.values.splitlines() if v.strip()]
    @classmethod
    def load(cls): return cls.objects.get_or_create(pk=1)[0]

GRADS = [("g1", "Navy"), ("g2", "Teal"), ("g3", "Purple"), ("g4", "Gold"), ("g5", "Green")]
class Service(models.Model):
    slug = models.SlugField(unique=True); title = models.CharField(max_length=150); icon = models.CharField(max_length=8, default="🌍")
    grad = models.CharField("Colour theme", max_length=3, choices=GRADS, default="g1")
    tagline = models.CharField(max_length=250); intro = models.TextField()
    cta_label = models.CharField(max_length=60, default="Make an Enquiry")
    tags_title = models.CharField(max_length=80, blank=True, help_text="Heading for the tag list, e.g. 'Popular destinations'.")
    note = models.TextField(blank=True, help_text="Disclaimer shown on the page.")
    order = models.PositiveIntegerField(default=0); published = models.BooleanField(default=True)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.title
    def _k(self, k): return self.items.filter(kind=k)
    offers = property(lambda s: s._k("offer")); audience = property(lambda s: s._k("audience"))
    steps = property(lambda s: s._k("step")); faqs = property(lambda s: s._k("faq")); tags = property(lambda s: s._k("tag"))

class ServiceItem(models.Model):
    KINDS = [("offer", "What we offer"), ("audience", "Who it's for"), ("step", "How it works step"), ("faq", "FAQ"), ("tag", "Tag (destination/product)")]
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="items")
    kind = models.CharField(max_length=10, choices=KINDS); title = models.CharField(max_length=200, help_text="Offer title, audience, step, question or tag.")
    description = models.TextField(blank=True, help_text="Offer description or FAQ answer.")
    order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["kind", "order", "id"]
    def __str__(self): return self.title

class Product(models.Model):
    slug = models.SlugField(unique=True); name = models.CharField(max_length=150); category = models.CharField(max_length=80)
    icon = models.CharField(max_length=8, default="📦"); image_url = models.URLField(blank=True)
    description = models.CharField(max_length=300); points = models.TextField(blank=True, help_text="One bullet per line.")
    specs = models.TextField(blank=True, help_text="Specifications, grades, MOQ, packaging, origin.")
    order = models.PositiveIntegerField(default=0); published = models.BooleanField(default=True)
    class Meta: ordering = ["category", "order", "id"]
    def __str__(self): return self.name
    @property
    def point_list(self): return [p.strip() for p in self.points.splitlines() if p.strip()]

class Post(models.Model):
    slug = models.SlugField(unique=True); title = models.CharField(max_length=200); tag = models.CharField(max_length=40, default="Insights")
    summary = models.CharField(max_length=300); body = models.TextField(help_text="Separate paragraphs with a blank line.")
    image_url = models.URLField(blank=True); date = models.DateField(default=timezone.now); published = models.BooleanField(default=True)
    class Meta: ordering = ["-date", "-id"]
    def __str__(self): return self.title
    @property
    def paragraphs(self): return [p.strip() for p in self.body.split("\n\n") if p.strip()]

class Ebook(models.Model):
    title = models.CharField(max_length=200); tag = models.CharField(max_length=40, default="Guide"); description = models.CharField(max_length=300)
    cover_url = models.URLField(blank=True); file_url = models.URLField(blank=True, help_text="Direct link to the PDF. Leave blank to show 'Request this ebook'.")
    order = models.PositiveIntegerField(default=0); published = models.BooleanField(default=True)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.title

class FAQ(models.Model):
    group = models.CharField(max_length=80, default="General"); question = models.CharField(max_length=250); answer = models.TextField()
    order = models.PositiveIntegerField(default=0); published = models.BooleanField(default=True)
    class Meta: ordering = ["group", "order", "id"]; verbose_name = "FAQ"
    def __str__(self): return self.question

class Region(models.Model):
    name = models.CharField(max_length=80); description = models.CharField(max_length=250)
    order = models.PositiveIntegerField(default=0); published = models.BooleanField(default=True)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.name

class HomeItem(models.Model):
    KINDS = [("why", "Why choose us"), ("step", "How it works"), ("stat", "Statistic")]
    kind = models.CharField(max_length=5, choices=KINDS); title = models.CharField(max_length=120)
    description = models.CharField(max_length=250, blank=True, help_text="For statistics without a number, put the text here.")
    value = models.PositiveIntegerField(null=True, blank=True, help_text="Statistics only: number to count up to. Only enter real figures.")
    order = models.PositiveIntegerField(default=0); published = models.BooleanField(default=True)
    class Meta: ordering = ["kind", "order", "id"]
    def __str__(self): return f"{self.get_kind_display()}: {self.title}"

class Testimonial(models.Model):
    name = models.CharField(max_length=100); role = models.CharField("Role / company", max_length=120, blank=True); country = models.CharField(max_length=60, blank=True)
    quote = models.TextField(); rating = models.PositiveSmallIntegerField(default=5); photo_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False, help_text="Show on the home page."); published = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created"]
    def __str__(self): return f"{self.name} ({'live' if self.published else 'pending'})"
    @property
    def stars(self): return "★" * max(1, min(5, self.rating))

class Partner(models.Model):
    name = models.CharField(max_length=120); category = models.CharField(max_length=80, blank=True, help_text="e.g. Logistics, Supplier, Airline")
    logo_url = models.URLField(blank=True); website = models.URLField(blank=True); description = models.CharField(max_length=300, blank=True)
    order = models.PositiveIntegerField(default=0); published = models.BooleanField(default=False, help_text="Only publish confirmed partners.")
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.name

class Job(models.Model):
    slug = models.SlugField(unique=True); title = models.CharField(max_length=150); department = models.CharField(max_length=80, blank=True)
    location = models.CharField(max_length=100, default="Nigeria"); job_type = models.CharField(max_length=40, default="Full-time")
    description = models.TextField(); requirements = models.TextField(blank=True, help_text="One per line.")
    closing_date = models.DateField(null=True, blank=True); published = models.BooleanField(default=True); created = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created"]
    def __str__(self): return self.title
    @property
    def req_list(self): return [r.strip() for r in self.requirements.splitlines() if r.strip()]

class JobApplication(models.Model):
    job = models.ForeignKey(Job, null=True, blank=True, on_delete=models.SET_NULL, help_text="Empty = general application")
    name = models.CharField(max_length=100); email = models.EmailField(); phone = models.CharField(max_length=30)
    cv_link = models.URLField("CV / portfolio link", blank=True); message = models.TextField()
    reviewed = models.BooleanField(default=False); created = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created"]
    def __str__(self): return f"{self.name} → {self.job or 'General'}"

class Enquiry(models.Model):
    STATUS = [("new", "New"), ("contacted", "Contacted"), ("progress", "In progress"), ("closed", "Closed")]
    service = models.CharField(max_length=60); name = models.CharField(max_length=100); email = models.EmailField(); phone = models.CharField(max_length=30)
    country = models.CharField(max_length=60); destination = models.CharField(max_length=80, blank=True); details = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS, default="new"); notes = models.TextField(blank=True, help_text="Internal notes.")
    created = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created"]; verbose_name_plural = "Enquiries"
    def __str__(self): return f"{self.name} – {self.service}"

class Subscriber(models.Model):
    email = models.EmailField(unique=True); created = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created"]
    def __str__(self): return self.email
