from django.contrib import admin
from django.utils.html import format_html
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "image_preview", "no_of_page", "price", "created_at", "updated_at")
    search_fields = ("title",)
    list_filter = ("created_at", "updated_at")
    readonly_fields = ("image_preview", "created_at", "updated_at")

    fields = (
        "title",
        "brief",
        "image",
        "image_preview",
        "no_of_page",
        "price",
        "created_at",
        "updated_at",
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" alt="{}" style="height: 64px; width: 64px; object-fit: contain; border-radius: 8px; background: #fff;" />',
                obj.image.url,
                obj.title,
            )
        return "No image"

    image_preview.short_description = "Image"
