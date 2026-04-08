from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "no_of_page", "price", "created_at", "updated_at")
    search_fields = ("title",)
    list_filter = ("created_at", "updated_at")
