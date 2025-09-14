from django.contrib import admin
from .models import City, Area


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ['name', 'city']
    list_filter = ['city']
    search_fields = ['name']
