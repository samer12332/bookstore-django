from django.http import HttpResponse
from django.core.files.storage import default_storage
from django.db import IntegrityError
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
            try:
                book.save()
                return redirect("books:book_detail", id=book.id)
            except IntegrityError:
                form.add_error("title", "A book with this title already exists.")
    else:
        form = BookForm()

    return render(request, "books/add.html", {"form": form})


def book_edit(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        form = BookForm(
            request.POST,
            request.FILES,
            book_instance=book,
            require_image=False,
        )
        if form.is_valid():
            old_image_name = book.image.name if book.image else ""

            book.title = form.cleaned_data["title"]
            book.brief = form.cleaned_data["brief"]
            book.no_of_page = form.cleaned_data["no_of_page"]
            book.price = form.cleaned_data["price"]

            new_image = form.cleaned_data.get("image")
            if new_image:
                book.image = new_image

            try:
                book.save()
            except IntegrityError:
                form.add_error("title", "A book with this title already exists.")
                return render(request, "books/edit.html", {"form": form, "book": book})

            if new_image and old_image_name and old_image_name != book.image.name:
                if default_storage.exists(old_image_name):
                    default_storage.delete(old_image_name)

            return redirect("books:book_detail", id=book.id)
    else:
        form = BookForm(
            initial={
                "title": book.title,
                "brief": book.brief,
                "no_of_page": book.no_of_page,
                "price": book.price,
            },
            book_instance=book,
            require_image=False,
        )

    return render(request, "books/edit.html", {"form": form, "book": book})


def book_delete(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        image_name = book.image.name if book.image else ""
        book.delete()
        if image_name and default_storage.exists(image_name):
            default_storage.delete(image_name)
        return redirect("books:book_list")

    return render(request, "books/delete.html", {"book": book})


def custom_404(request, exception):
    return render(request, "404.html", status=404)
