from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import Author


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "gender", "books_count", "open_author", "created_at", "updated_at")
    list_display_links = ("id", "name")
    search_fields = ("name", "email")
    list_filter = ("gender", "created_at", "updated_at")
    readonly_fields = ("books_list", "created_at", "updated_at")

    fields = (
        "name",
        "email",
        "bio",
        "gender",
        "books_list",
        "created_at",
        "updated_at",
    )

    def books_count(self, obj):
        return obj.books.count()

    books_count.short_description = "Books"

    def books_list(self, obj):
        return ", ".join(obj.books.values_list("title", flat=True)) or "No linked books"

    books_list.short_description = "Linked Books"

    def open_author(self, obj):
        url = reverse("admin:authors_author_change", args=[obj.id])
        return format_html('<a href="{}">Open</a>', url)

    open_author.short_description = "Open"
