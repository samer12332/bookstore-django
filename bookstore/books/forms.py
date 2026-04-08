from django import forms
from django.core.validators import MinValueValidator

from .models import Book


class BookForm(forms.Form):
    title = forms.CharField(max_length=255, required=True)
    brief = forms.CharField(widget=forms.Textarea, required=True)
    image = forms.ImageField(required=True)
    no_of_page = forms.IntegerField(
        required=True,
        validators=[MinValueValidator(1)],
    )
    price = forms.DecimalField(
        required=True,
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
    )

    def clean_title(self):
        title = self.cleaned_data["title"]
        if not title:
            raise forms.ValidationError("Title cannot be empty.")
        if Book.objects.filter(title=title).exists():
            raise forms.ValidationError("A book with this title already exists.")
        return title

    def clean_brief(self):
        brief = self.cleaned_data["brief"]
        if not brief:
            raise forms.ValidationError("Brief cannot be empty.")
        return brief
