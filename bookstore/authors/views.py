from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.views import View

from .forms import AuthorForm
from .models import Author


class AuthorListView(View):
    template_name = "authors/index.html"

    def get_queryset(self):
        return Author.objects.all().prefetch_related("books").order_by("-created_at")

    def get(self, request):
        authors = self.get_queryset()
        return render(request, self.template_name, {"authors": authors})


class AuthorDetailView(View):
    template_name = "authors/show.html"

    def get_queryset(self):
        return Author.objects.prefetch_related("books")

    def get(self, request, id):
        author = get_object_or_404(self.get_queryset(), id=id)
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


def index(request, id=None):
    return HttpResponseRedirect(reverse("authors:author_list"))
