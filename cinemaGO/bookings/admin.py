from django.contrib import admin
from .models import Cart, CartItem, Booking, BookingSeat


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    inlines = [CartItemInline]


class BookingSeatInline(admin.TabularInline):
    model = BookingSeat
    extra = 0


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['user', 'showtime', 'total_amount', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    inlines = [BookingSeatInline]
