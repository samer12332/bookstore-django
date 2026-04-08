from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from django.shortcuts import render

from .forms import BookForm
from .models import Book


def book_list(request):
    books = Book.objects.all().order_by("-created_at")
    return render(request, "books/index.html", {"books": books})


def book_detail(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, "books/show.html", {"book": book})


def book_add(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = Book(
                title=form.cleaned_data["title"],
                brief=form.cleaned_data["brief"],
                image=form.cleaned_data["image"],
                no_of_page=form.cleaned_data["no_of_page"],
                price=form.cleaned_data["price"],
            )
            book.save()
            return redirect("books:book_detail", id=book.id)
    else:
        form = BookForm()

    return render(request, "books/add.html", {"form": form})


def book_edit(request, id):
    return HttpResponse(f"Edit book page: {id}")


def book_delete(request, id):
    return HttpResponse(f"Delete book page: {id}")


def custom_404(request, exception):
    return render(request, "404.html", status=404)
