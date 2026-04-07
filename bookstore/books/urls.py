from django.urls import path
from django.views.generic import RedirectView
from . import views

app_name = "books"

urlpatterns = [
    path("books/", views.book_list, name="index"),
    path("books/<int:id>/", views.book_detail, name="detail"),
]
