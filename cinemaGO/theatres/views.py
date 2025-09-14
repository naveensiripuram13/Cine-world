from django.shortcuts import render
from .models import Theatre


def theatre_list(request):
    theatres = Theatre.objects.select_related('city', 'area').all()
    return render(request, 'theatres/list.html', {'theatres': theatres})
