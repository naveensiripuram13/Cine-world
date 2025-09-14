from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from datetime import timedelta
from .models import Movie, ShowTime


def movie_list(request):
    query = request.GET.get('q', '')
    movies = Movie.objects.all()
    if query:
        movies = movies.filter(title__icontains=query)
    return render(request, 'movies/list.html', {'movies': movies, 'query': query})


def home_view(request):
    """Homepage with welcome message and login/register buttons"""
    # Get movies with upcoming showtimes for the next week
    today = timezone.now().date()
    week_later = today + timedelta(days=7)
    
    upcoming_showtimes = ShowTime.objects.filter(
        start_at__date__range=[today, week_later],
        is_active=True
    ).select_related('movie', 'screen__theatre').order_by('start_at')[:6]
    
    return render(request, 'movies/home.html', {
        'upcoming_showtimes': upcoming_showtimes,
        'query': request.GET.get('q', '')
    })


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    # Show showtimes for the next week only
    today = timezone.now().date()
    week_later = today + timedelta(days=7)
    
    showtimes = movie.showtimes.filter(
        start_at__date__range=[today, week_later],
        is_active=True
    ).select_related('screen__theatre').order_by('start_at')
    
    return render(request, 'movies/detail.html', {'movie': movie, 'showtimes': showtimes})
