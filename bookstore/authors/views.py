from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.views import View

from .forms import AuthorForm
from .models import Author


class AuthorListView(View):
    template_name = "authors/index.html"

    def get(self, request):
        authors = Author.objects.all().order_by("-created_at")
        return render(request, self.template_name, {"authors": authors})


class AuthorDetailView(View):
    template_name = "authors/show.html"

    def get(self, request, id):
        author = get_object_or_404(Author, id=id)
        return render(request, self.template_name, {"author": author})


class AuthorCreateView(View):
    template_name = "authors/add.html"

    def get(self, request):
        form = AuthorForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = AuthorForm(request.POST)
        if form.is_valid():
            author = form.save()
            return HttpResponseRedirect(reverse("authors:author_detail", args=[author.id]))
        return render(request, self.template_name, {"form": form})


class AuthorUpdateView(View):
    template_name = "authors/edit.html"

    def get_author(self, id):
        return get_object_or_404(Author, id=id)

    def get(self, request, id):
        author = self.get_author(id)
        form = AuthorForm(instance=author)
        return render(request, self.template_name, {"form": form, "author": author})

    def post(self, request, id):
        author = self.get_author(id)
        form = AuthorForm(request.POST, instance=author)
        if form.is_valid():
            author = form.save()
            return HttpResponseRedirect(reverse("authors:author_detail", args=[author.id]))
        return render(request, self.template_name, {"form": form, "author": author})


class AuthorDeleteView(View):
    template_name = "authors/delete.html"

    def get_author(self, id):
        return get_object_or_404(Author, id=id)

    def get(self, request, id):
        author = self.get_author(id)
        return render(request, self.template_name, {"author": author})

    def post(self, request, id):
        author = self.get_author(id)
        author.delete()
        return HttpResponseRedirect(reverse("authors:author_list"))


def index(request, id=None):
    return HttpResponseRedirect(reverse("authors:author_list"))
