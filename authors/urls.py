from django.urls import path
from . import views

app_name = "authors"

urlpatterns = [
    path("", views.AuthorListView.as_view(), name="author_list"),
    path("<int:id>/", views.AuthorDetailView.as_view(), name="author_detail"),
    path("add/", views.AuthorCreateView.as_view(), name="author_create"),
    path("<int:id>/edit/", views.AuthorUpdateView.as_view(), name="author_update"),
    path("<int:id>/delete/", views.AuthorDeleteView.as_view(), name="author_delete"),
]
