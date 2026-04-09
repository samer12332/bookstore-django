from django.shortcuts import render
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.views import View

from .models import Author


class AuthorListView(View):
    template_name = "authors/index.html"

    def get_queryset(self):
        return Author.objects.all().prefetch_related("books").order_by("-created_at")

    def get(self, request):
        authors = self.get_queryset()
        return render(request, self.template_name, {"authors": authors})


def index(request, id=None):
    return HttpResponseRedirect(reverse("authors:author_list"))
