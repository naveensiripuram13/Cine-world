from django.urls import path
from . import views


app_name = 'bookings'


urlpatterns = [
    path('cart/', views.cart_view, name='cart'),
    path('showtime/<int:showtime_id>/seats/', views.seat_map_view, name='seat_map'),
    path('add/', views.add_to_cart_view, name='add_to_cart'),
    path('remove/<int:item_id>/', views.remove_from_cart_view, name='remove_from_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('success/<int:booking_id>/', views.success_view, name='success'),
]

