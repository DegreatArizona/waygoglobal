from django.core.management.base import BaseCommand
from core.models import *
from core import data as D

class Command(BaseCommand):
    help = "Load starter content (only into empty tables)."
    def handle(self, *a, **k):
        SiteSettings.load()
        if not Service.objects.exists():
            for i, (slug, s) in enumerate(D.SERVICES.items()):
                sv = Service.objects.create(slug=slug, title=s["title"], icon=s["icon"], grad=s["grad"], tagline=s["tagline"], intro=s["intro"], cta_label=s["cta"], tags_title=s["extra_title"], note=s["note"], order=i)
                n = 0
                for t, d in s["offers"]: ServiceItem.objects.create(service=sv, kind="offer", title=t, description=d, order=n); n += 1
                for j, t in enumerate(s["audience"]): ServiceItem.objects.create(service=sv, kind="audience", title=t, order=j)
                for j, t in enumerate(s["steps"]): ServiceItem.objects.create(service=sv, kind="step", title=t, order=j)
                for j, (q, ans) in enumerate(s["faqs"]): ServiceItem.objects.create(service=sv, kind="faq", title=q, description=ans, order=j)
                for j, t in enumerate(s["extra"]): ServiceItem.objects.create(service=sv, kind="tag", title=t, order=j)
        if not Product.objects.exists():
            for i, p in enumerate(D.PRODUCTS): Product.objects.create(slug=p["slug"], name=p["name"], category=p["cat"], icon=p["icon"], description=p["desc"], points="\n".join(p["pts"]), specs=p["spec"], order=i)
        if not Post.objects.exists():
            for p in D.POSTS: Post.objects.create(slug=p["slug"], title=p["title"], tag=p["tag"], summary=p["summary"], body="\n\n".join(p["body"]))
        if not Ebook.objects.exists():
            for i, e in enumerate(D.EBOOKS): Ebook.objects.create(title=e["title"], tag=e["tag"], description=e["desc"], order=i)
        if not FAQ.objects.exists():
            for g, qs in D.FAQS:
                for i, (q, ans) in enumerate(qs): FAQ.objects.create(group=g, question=q, answer=ans, order=i)
        if not Region.objects.exists():
            for i, (n, d) in enumerate(D.REGIONS): Region.objects.create(name=n, description=d, order=i)
        if not HomeItem.objects.exists():
            for i, t in enumerate(["Professional service", "International business connections", "Customer-focused solutions", "Reliable supplier networks", "Flexible commercial arrangements", "Transparency & long-term relationships"]): HomeItem.objects.create(kind="why", title=t, order=i)
            for i, t in enumerate(["Submit an enquiry", "Discuss your requirements", "Receive a proposal or quotation", "Confirm the arrangement", "Receive coordination & support"]): HomeItem.objects.create(kind="step", title=t, order=i)
            for i, (t, v, d) in enumerate([("Service divisions", 5, ""), ("World regions served", 6, ""), ("Enquiry categories", 10, ""), ("Based, globally minded", None, "Nigeria")]): HomeItem.objects.create(kind="stat", title=t, value=v, description=d, order=i)
        self.stdout.write("Seeded.")
