from django.contrib import admin
from django.urls import path
from blog import views
from debug_toolbar.toolbar import debug_toolbar_urls
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.post_list, name='home'),
    path('posts/', views.post_list, name='post_list'), 
    path('about/', views.about, name='about'),
    path('posts/card/<slug:post_slug>/', views.post_card_fragment, name='post_card_fragment'),
    path('posts/<slug:post_slug>/', views.post_detail, name='post_detail'),
]

if settings.DEBUG:
    urlpatterns += debug_toolbar_urls()