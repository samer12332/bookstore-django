from django.shortcuts import render

from .data import get_all_authors


def index(request):
    authors = get_all_authors()
    return render(request, "authors/index.html", {"authors": authors})
