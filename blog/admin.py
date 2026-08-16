from django.contrib import admin
from .models import BlogPost, BlogCategory, BlogComment, Newsletter


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'is_featured', 'is_published', 'views', 'created_at')
    list_filter = ('is_featured', 'is_published', 'category', 'created_at')
    search_fields = ('title', 'content', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Basic Info', {'fields': ('title', 'slug', 'author', 'category')}),
        ('Content', {'fields': ('content', 'excerpt', 'featured_image')}),
        ('Status', {'fields': ('is_featured', 'is_published', 'published_date')}),
        ('Stats', {'fields': ('views',)}),
    )
    readonly_fields = ('views', 'created_at', 'updated_at')


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'created_at')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('created_at',)

@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ('email_address', 'created_at')
    search_fields = ('email_address',)
    readonly_fields = ('created_at',)