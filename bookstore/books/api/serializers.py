from rest_framework import serializers

from authors.models import Author
from ..models import Book


class BookSerializer(serializers.ModelSerializer):
    # Uses Author.__str__(), which returns the author name.
    authors = serializers.StringRelatedField(many=True, read_only=True)
    # Accept author IDs when creating/updating books.
    author_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Author.objects.all(),
        write_only=True,
        source="authors",
        required=False,
    )

    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "brief",
            "image",
            "no_of_page",
            "price",
            "created_at",
            "updated_at",
            "authors",
            "author_ids",
        ]
