from django.urls import path
from . import views


app_name = 'theatres'


urlpatterns = [
    path('', views.theatre_list, name='list'),
]










