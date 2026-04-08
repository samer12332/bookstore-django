from django import forms
from django.core.validators import MinValueValidator

from .models import Book


class BookForm(forms.Form):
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

        if Book.objects.filter(title=title).exists():
            raise forms.ValidationError("A book with this title already exists.")

        return title
