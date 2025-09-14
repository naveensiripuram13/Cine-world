from django.contrib import admin
from .models import Movie, Language, ShowTime


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'language', 'release_date']
    list_filter = ['language', 'release_date']
    search_fields = ['title']


@admin.register(ShowTime)
class ShowTimeAdmin(admin.ModelAdmin):
    list_display = ['movie', 'screen', 'start_at', 'is_active']
    list_filter = ['movie', 'screen', 'start_at', 'is_active']
