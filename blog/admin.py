from django.contrib import admin
from .models import Category, Post

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "slug")

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "category")
    search_fields = ("title", "text")
