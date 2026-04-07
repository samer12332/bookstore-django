from django.urls import path
from django.views.generic import RedirectView
from . import views

app_name = "books"

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="books:index", permanent=False), name="home"),
    path("books/", views.book_list, name="index"),
    path("books/<int:id>/", views.book_detail, name="detail"),
]
