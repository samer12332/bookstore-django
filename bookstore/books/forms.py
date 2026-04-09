from django import forms
from django.core.validators import MinValueValidator

from authors.models import Author
from .models import Book


class BookForm(forms.Form):
    def __init__(self, *args, **kwargs):
        self.book_instance = kwargs.pop("book_instance", None)
        require_image = kwargs.pop("require_image", True)
        super().__init__(*args, **kwargs)
        self.fields["image"].required = require_image
        self.fields["authors"].queryset = Author.objects.all().order_by("name")

    title = forms.CharField(
        max_length=255,
        required=True,
        error_messages={"required": "Title is required."},
    )

    brief = forms.CharField(
        widget=forms.Textarea,
        required=True,
        error_messages={"required": "Brief is required."},
    )

    image = forms.ImageField(
        required=True,
        error_messages={"required": "Please upload a book image."},
    )

    authors = forms.ModelMultipleChoiceField(
        queryset=Author.objects.none(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    no_of_page = forms.IntegerField(
        required=True,
        validators=[MinValueValidator(1)],
        error_messages={"required": "Number of pages is required."},
    )

    price = forms.DecimalField(
        required=True,
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        error_messages={"required": "Price is required."},
    )

    def clean_title(self):
        title = self.cleaned_data["title"]

        existing_book = Book.objects.filter(title__iexact=title)
        if self.book_instance is not None:
            existing_book = existing_book.exclude(id=self.book_instance.id)

        if existing_book.exists():
            raise forms.ValidationError("A book with this title already exists.")

        return title
