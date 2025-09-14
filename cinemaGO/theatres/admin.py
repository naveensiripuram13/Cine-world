from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path
from django.http import HttpResponseRedirect
from django.contrib import messages
from .models import Theatre, Screen, Seat, SeatType


class SeatInline(admin.TabularInline):
    model = Seat
    extra = 0
    fields = ['row', 'number', 'seat_type']
    ordering = ['row', 'number']


@admin.register(Theatre)
class TheatreAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'area']
    list_filter = ['city', 'area']
    search_fields = ['name']


@admin.register(Screen)
class ScreenAdmin(admin.ModelAdmin):
    list_display = ['name', 'theatre', 'seat_count']
    list_filter = ['theatre']
    inlines = [SeatInline]
    
    def seat_count(self, obj):
        return obj.seats.count()
    seat_count.short_description = 'Total Seats'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('add-balcony-seats/<int:screen_id>/', self.add_balcony_seats, name='theatres_screen_add_balcony_seats'),
        ]
        return custom_urls + urls
    
    def add_balcony_seats(self, request, screen_id):
        try:
            screen = Screen.objects.get(id=screen_id)
            # Get or create Balcony seat type
            seat_type, created = SeatType.objects.get_or_create(
                name='Balcony',
                defaults={'price': 500.0}
            )
            
            # Create seats A1 to A10
            seats_created = 0
            for seat_num in range(1, 11):
                seat, created = Seat.objects.get_or_create(
                    screen=screen,
                    row='A',
                    number=seat_num,
                    defaults={'seat_type': seat_type}
                )
                if created:
                    seats_created += 1
            
            messages.success(request, f'Successfully created {seats_created} balcony seats for {screen.name}')
        except Screen.DoesNotExist:
            messages.error(request, 'Screen not found')
        
        return redirect(f'../{screen_id}/change/')


@admin.register(SeatType)
class SeatTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ['screen', 'row', 'number', 'seat_type']
    list_filter = ['screen', 'seat_type']
    search_fields = ['screen__name', 'row', 'number']
    ordering = ['screen', 'row', 'number']
