from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Service, Product, Post, Job
class Static(Sitemap):
    priority = 0.8
    def items(self): return ["home","about","services","contact","enquiry","products","blog","ebooks","faq","reach","partners","testimonials","careers"]
    def location(self, n): return reverse(n)
def mk(model, name, prio, arg="slug"):
    class S(Sitemap):
        priority = prio
        def items(self): return model.objects.filter(published=True)
        def location(self, o): return reverse(name, args=[o.slug])
    return S
sitemaps = {"static": Static, "services": mk(Service, "detail", .9), "products": mk(Product, "product", .7), "blog": mk(Post, "post", .6), "jobs": mk(Job, "job", .5)}
