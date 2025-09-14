from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from movies.models import Movie
from bookings.models import Booking
from .models import MovieLike, MovieRating


def _user_has_booking_for_movie(user, movie) -> bool:
    return Booking.objects.filter(user=user, showtime__movie=movie).exists()


@login_required
def like_movie(request, movie_id: int):
    movie = get_object_or_404(Movie, id=movie_id)
    if not _user_has_booking_for_movie(request.user, movie):
        messages.error(request, 'You can like a movie only after booking it.')
        return redirect('movies:detail', pk=movie.id)
    MovieLike.objects.get_or_create(user=request.user, movie=movie)
    messages.success(request, 'Thanks for liking the movie!')
    return redirect('movies:detail', pk=movie.id)


@login_required
def rate_movie(request, movie_id: int):
    if request.method != 'POST':
        return redirect('movies:detail', pk=movie_id)
    movie = get_object_or_404(Movie, id=movie_id)
    if not _user_has_booking_for_movie(request.user, movie):
        messages.error(request, 'You can rate a movie only after booking it.')
        return redirect('movies:detail', pk=movie.id)
    stars = int(request.POST.get('stars', '0'))
    if stars < 1 or stars > 5:
        messages.error(request, 'Rating must be between 1 and 5.')
        return redirect('movies:detail', pk=movie.id)
    MovieRating.objects.update_or_create(user=request.user, movie=movie, defaults={'stars': stars})
    messages.success(request, 'Thanks for your rating!')
    return redirect('movies:detail', pk=movie.id)
