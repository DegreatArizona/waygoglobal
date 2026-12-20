import csv
from django.contrib import admin
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from .models import *

admin.site.site_header = "WayGo Global Administration"; admin.site.site_title = "WayGo Admin"; admin.site.index_title = "Manage website content"

def export_csv(modeladmin, request, qs):
    r = HttpResponse(content_type="text/csv"); r["Content-Disposition"] = f'attachment; filename="{qs.model._meta.model_name}.csv"'
    w = csv.writer(r); names = [f.name for f in qs.model._meta.fields]; w.writerow(names)
    for o in qs: w.writerow([getattr(o, n) for n in names])
    return r
export_csv.short_description = "Export selected to CSV"
def publish(m, r, qs): qs.update(published=True)
publish.short_description = "Publish selected"
def unpublish(m, r, qs): qs.update(published=False)
unpublish.short_description = "Unpublish selected"

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = [("Company", {"fields": ["company_name", "brand_name", "slogan", "logo_url", "registration_number"]}),
      ("Contact", {"fields": ["whatsapp_number", "phone_display", "email", "enquiry_email", "address"]}),
      ("Social media", {"fields": ["instagram", "facebook", "x_twitter", "linkedin", "tiktok", "youtube"]}),
      ("Home page hero", {"fields": ["hero_eyebrow", "hero_headline", "hero_text"]}), ("SEO", {"fields": ["meta_description"]}),
      ("About page", {"fields": ["about_intro", "vision", "mission", "values"]}), ("Legal pages", {"fields": ["privacy_text", "terms_text"]})]
    def has_add_permission(self, request): return not SiteSettings.objects.exists()
    def has_delete_permission(self, request, obj=None): return False
    def changelist_view(self, request, extra_context=None):
        o = SiteSettings.load(); return HttpResponseRedirect(reverse("admin:core_sitesettings_change", args=[o.pk]))

class ItemInline(admin.TabularInline):
    model = ServiceItem; extra = 2; fields = ["kind", "title", "description", "order"]

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "order", "published"]; list_editable = ["order", "published"]; prepopulated_fields = {"slug": ["title"]}
    inlines = [ItemInline]; actions = [publish, unpublish]

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "order", "published"]; list_editable = ["order", "published"]; list_filter = ["category", "published"]
    search_fields = ["name"]; prepopulated_fields = {"slug": ["name"]}; actions = [publish, unpublish]

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "tag", "date", "published"]; list_editable = ["published"]; list_filter = ["tag", "published"]
    search_fields = ["title", "body"]; prepopulated_fields = {"slug": ["title"]}; actions = [publish, unpublish]

@admin.register(Ebook)
class EbookAdmin(admin.ModelAdmin):
    list_display = ["title", "tag", "file_url", "order", "published"]; list_editable = ["order", "published"]; actions = [publish, unpublish]

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ["question", "group", "order", "published"]; list_editable = ["order", "published"]; list_filter = ["group"]; search_fields = ["question"]

@admin.register(Region)
class RegionAdmin(admin.ModelAdmin): list_display = ["name", "order", "published"]; list_editable = ["order", "published"]

@admin.register(HomeItem)
class HomeItemAdmin(admin.ModelAdmin): list_display = ["title", "kind", "value", "order", "published"]; list_editable = ["order", "published"]; list_filter = ["kind"]

def approve(m, r, qs): qs.update(published=True)
approve.short_description = "Approve & publish selected"
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ["name", "role", "country", "rating", "featured", "published", "created"]; list_editable = ["featured", "published"]
    list_filter = ["published", "featured"]; actions = [approve, unpublish]

@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin): list_display = ["name", "category", "order", "published"]; list_editable = ["order", "published"]; actions = [publish, unpublish]

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ["title", "department", "location", "closing_date", "published"]; list_editable = ["published"]
    prepopulated_fields = {"slug": ["title"]}; actions = [publish, unpublish]

@admin.register(JobApplication)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ["name", "job", "email", "phone", "reviewed", "created"]; list_editable = ["reviewed"]; list_filter = ["reviewed", "job"]
    search_fields = ["name", "email"]; actions = [export_csv]
    readonly_fields = ["job", "name", "email", "phone", "cv_link", "message", "created"]
    def has_add_permission(self, request): return False

def mark(status):
    def f(m, r, qs): qs.update(status=status)
    f.short_description = f"Mark as {status}"; f.__name__ = f"mark_{status}"; return f
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ["name", "service", "country", "phone", "email", "status", "created"]; list_editable = ["status"]
    list_filter = ["status", "service", "country"]; search_fields = ["name", "email", "phone", "details"]; date_hierarchy = "created"
    readonly_fields = ["service", "name", "email", "phone", "country", "destination", "details", "created"]
    actions = [mark("contacted"), mark("progress"), mark("closed"), export_csv]
    def has_add_permission(self, request): return False

@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin): list_display = ["email", "created"]; actions = [export_csv]
