from django.urls import path
from . import views


app_name = 'movies'


urlpatterns = [
    path('', views.home_view, name='home'),
    path('movies/', views.movie_list, name='list'),
    path('<int:pk>/', views.movie_detail, name='detail'),
]










