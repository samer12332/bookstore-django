from django.http import Http404
from django.shortcuts import render

from .data import get_all_books, get_book_by_id


def book_list(request):
    books = get_all_books()
    return render(request, "books/index.html", {"books": books})


def book_detail(request, id):
    book = get_book_by_id(id)
    if book is None:
        raise Http404("Book not found.")
    return render(request, "books/show.html", {"book": book})


def custom_404(request, exception):
    return render(request, "404.html", status=404)
