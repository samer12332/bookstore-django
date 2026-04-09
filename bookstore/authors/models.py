from django.db import models
from django.core.validators import MinLengthValidator


class Author(models.Model):
    GENDER_CHOICES = [
        ("male", "Male"),
        ("female", "Female"),
    ]

    name = models.CharField(
        max_length=100,
        blank=False,
        null=False,
        validators=[MinLengthValidator(2)],
    )
    email = models.EmailField(
        unique=True,
        blank=False,
        null=False,
    )
    bio = models.TextField(
        blank=False,
        null=False,
        validators=[MinLengthValidator(10)],
    )
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=False,
        null=False,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
