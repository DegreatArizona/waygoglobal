from django.urls import path
from . import views

urlpatterns = [
    path('blog/', views.blog_list, name='blog'),
    path('subscribe/', views.newsletter_subscribe, name='subscribe_news'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('blog/category/<slug:slug>/', views.blog_category, name='blog_category'),
]
