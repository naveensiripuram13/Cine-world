from django.contrib import admin
from .models import MovieLike, MovieRating


@admin.register(MovieLike)
class MovieLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'created_at']
    list_filter = ['created_at']


@admin.register(MovieRating)
class MovieRatingAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'stars', 'created_at']
    list_filter = ['stars', 'created_at']
