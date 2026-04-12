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
            "name": forms.TextInput(
                attrs={
                    "placeholder": "Enter author name",
                    "class": "w-full rounded-xl border border-slate-300 px-3 py-2 text-slate-900 shadow-sm focus:border-sky-500 focus:outline-none focus:ring-2 focus:ring-sky-500/30",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "placeholder": "Enter email address",
                    "class": "w-full rounded-xl border border-slate-300 px-3 py-2 text-slate-900 shadow-sm focus:border-sky-500 focus:outline-none focus:ring-2 focus:ring-sky-500/30",
                }
            ),
            "bio": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Write a short author bio",
                    "class": "w-full rounded-xl border border-slate-300 px-3 py-2 text-slate-900 shadow-sm focus:border-sky-500 focus:outline-none focus:ring-2 focus:ring-sky-500/30",
                }
            ),
            "gender": forms.Select(
                attrs={
                    "class": "w-full rounded-xl border border-slate-300 bg-white px-3 py-2 text-slate-900 shadow-sm focus:border-sky-500 focus:outline-none focus:ring-2 focus:ring-sky-500/30",
                }
            ),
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
