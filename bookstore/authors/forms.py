from django import forms

from .models import Author


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["name", "email", "bio", "gender"]
        labels = {
            "name": "Author Name",
            "email": "Email Address",
            "bio": "Biography",
            "gender": "Gender",
        }
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter author name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Enter email address"}),
            "bio": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Write a short author bio",
                }
            ),
            "gender": forms.Select(),
        }
        error_messages = {
            "name": {
                "required": "Name is required.",
            },
            "email": {
                "required": "Email is required.",
                "invalid": "Enter a valid email address.",
            },
            "bio": {
                "required": "Bio is required.",
            },
            "gender": {
                "required": "Gender is required.",
            },
        }
