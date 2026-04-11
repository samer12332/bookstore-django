from rest_framework import serializers

from ..models import Book


class BookSerializer(serializers.ModelSerializer):
    # Uses Author.__str__(), which returns the author name.
    authors = serializers.StringRelatedField(many=True, read_only=True)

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
        ]
