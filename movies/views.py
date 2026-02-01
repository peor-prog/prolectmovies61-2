from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Movie

class MovieListView(ListView):
    model = Movie
    ordering = ['-created_at']

class MovieDetailView(DetailView):
    model = Movie

class MovieCreateView(LoginRequiredMixin, CreateView):
    model = Movie
    fields = ['title', 'description', 'year', 'genres']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class MovieUpdateView(LoginRequiredMixin, UpdateView):
    model = Movie
    fields = ['title', 'description', 'year', 'genres']

class MovieDeleteView(LoginRequiredMixin, DeleteView):
    model = Movie
    success_url = reverse_lazy('movie_list')