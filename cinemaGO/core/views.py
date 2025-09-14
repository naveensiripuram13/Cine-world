from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.utils import timezone
from accounts.models import CustomUser
from bookings.models import Booking
from movies.models import Movie


@staff_member_required
def admin_dashboard(request):
    total_users = CustomUser.objects.count()
    total_bookings = Booking.objects.count()
    bookings_per_user = CustomUser.objects.annotate(n=Count('bookings')).order_by('-n')[:10]
    top_movies = Movie.objects.annotate(n=Count('showtimes__booking')).order_by('-n')[:10]
    today = timezone.now().date()
    return render(request, 'core/dashboard.html', {
        'total_users': total_users,
        'total_bookings': total_bookings,
        'bookings_per_user': bookings_per_user,
        'top_movies': top_movies,
        'today': today,
    })
