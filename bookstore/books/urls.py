from django.urls import include, path
from django.views.generic import RedirectView
from . import views

app_name = "books"

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="books:book_list", permanent=False), name="home"),
    path("api/", include("books.api.urls")),
    path("books/", views.book_list, name="book_list"),
    path("books/<int:id>/", views.book_detail, name="book_detail"),
    path("books/add/", views.book_add, name="book_add"),
    path("books/<int:id>/edit/", views.book_edit, name="book_edit"),
    path("books/<int:id>/delete/", views.book_delete, name="book_delete"),
]
