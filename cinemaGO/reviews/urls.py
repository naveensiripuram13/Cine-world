from django.urls import path
from . import views


app_name = 'reviews'


urlpatterns = [
    path('like/<int:movie_id>/', views.like_movie, name='like'),
    path('rate/<int:movie_id>/', views.rate_movie, name='rate'),
]

