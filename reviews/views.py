from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Review
from .forms import ReviewForm, MovieForm


def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'reviews/movie_list.html', {'movies': movies})


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    form = ReviewForm()
    if request.method == 'POST' and 'submit_review' in request.POST:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.save()
            return redirect('movie_detail', pk=movie.pk)
    return render(request, 'reviews/movie_detail.html', {'movie': movie, 'form': form})


def add_movie(request):
    form = MovieForm()
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            movie = form.save()
            return redirect('movie_detail', pk=movie.pk)
    return render(request, 'reviews/add_movie.html', {'form': form})


def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk)
    movie_pk = review.movie.pk
    if request.method == 'POST':
        review.delete()
        return redirect('movie_detail', pk=movie_pk)
    return render(request, 'reviews/confirm_delete.html', {'review': review})


def delete_movie(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.delete()
        return redirect('movie_list')
    return render(request, 'reviews/confirm_delete.html', {'movie': movie})
