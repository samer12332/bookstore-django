from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import render

from .models import Book


def book_list(request):
    books = Book.objects.all().order_by("-created_at")
    return render(request, "books/index.html", {"books": books})


def book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, "books/show.html", {"book": book})


def book_add(request):
    return HttpResponse("Add book page")


def book_edit(request, id):
    return HttpResponse(f"Edit book page: {id}")


def book_delete(request, id):
    return HttpResponse(f"Delete book page: {id}")


def custom_404(request, exception):
    return render(request, "404.html", status=404)
