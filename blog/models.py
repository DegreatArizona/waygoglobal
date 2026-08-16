from django.db import models
from cloudinary.models import CloudinaryField


class BlogCategory(models.Model):
    """Blog post category"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = "Blog Categories"
    
    def __str__(self):
        return self.name


class BlogPost(models.Model):
    """Blog post model"""
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    author = models.ForeignKey('accounts.UserProfile', on_delete=models.SET_NULL, null=True)
    category = models.ForeignKey(BlogCategory, on_delete=models.SET_NULL, null=True, related_name='posts')
    featured_image = CloudinaryField('Featured Image', blank=True, null=True)
    content = models.TextField()
    excerpt = models.CharField(max_length=500)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    views = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_date = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-published_date', '-created_at']
        verbose_name_plural = "Blog Posts"
    
    def __str__(self):
        return self.title


class BlogComment(models.Model):
    """Blog post comments"""
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=255)
    email = models.EmailField()
    message = models.TextField()
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Comment by {self.name} on {self.post.title}"

class Newsletter(models.Model):
    email_address = models.EmailField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ID: ({self.id}) Newsletter: {self.email_address}"