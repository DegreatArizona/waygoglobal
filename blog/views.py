from django.contrib import messages
from django.http import HttpResponseRedirect
from django.shortcuts import render
from .models import BlogPost, BlogCategory, Newsletter


def blog_list(request):
    """Blog listing page"""
    posts = BlogPost.objects.filter(is_published=True).all()
    featured_posts = posts.filter(is_featured=True)[:3]
    categories = BlogCategory.objects.all()
    context = {
        'posts': posts,
        'featured_posts': featured_posts,
        'categories': categories,
    }
    return render(request, 'pages/blog.html', context)


def blog_detail(request, slug):
    """Blog post detail"""
    post = BlogPost.objects.get(slug=slug)
    post.views += 1
    post.save()
    related_posts = BlogPost.objects.filter(category=post.category).exclude(slug=slug)[:3]
    comments = post.comments.filter(is_approved=True)
    context = {
        'post': post,
        'related_posts': related_posts,
        'comments': comments,
    }
    return render(request, 'pages/blog_detail.html', context)


def blog_category(request, slug):
    """Blog category posts"""
    category = BlogCategory.objects.get(slug=slug)
    posts = category.posts.filter(is_published=True)
    context = {
        'category': category,
        'posts': posts,
    }
    return render(request, 'pages/blog_category.html', context)

def newsletter_signup(request):
    """Newsletter signup page"""
    return render(request, 'pages/newsletter_signup.html')

def newsletter_subscribe(request):
    if request.method == "POST":
        try:
            new_sub = Newsletter.objects.create(
                email_address=request.POST.get("email")
            )
            new_sub.save()
            messages.success(request, f"You have successfully subscribed to our newsletter as {new_sub.email_address}!")
        except Exception as e:
            messages.warning(request, f"An Error occured\nDetails: {e}")
    return HttpResponseRedirect('/')