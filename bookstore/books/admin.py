from django.contrib import admin
from django.utils.html import format_html
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "authors_list", "image_preview", "no_of_page", "price", "created_at", "updated_at")
    search_fields = ("title", "authors__name")
    list_filter = ("authors", "created_at", "updated_at")
    readonly_fields = ("image_preview", "created_at", "updated_at")
    filter_horizontal = ("authors",)

    fields = (
        "title",
        "brief",
        "image",
        "image_preview",
        "authors",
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

    def authors_list(self, obj):
        return ", ".join(obj.authors.values_list("name", flat=True)) or "No authors"

    authors_list.short_description = "Authors"
