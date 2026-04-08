from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=255, unique=True)
    brief = models.TextField()
    image = models.ImageField(upload_to="books/")
    no_of_page = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
