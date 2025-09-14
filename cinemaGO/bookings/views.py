from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.http import JsonResponse
from movies.models import ShowTime
from theatres.models import Seat
from .models import Cart, CartItem, Booking, BookingSeat
import qrcode
from io import BytesIO
from django.core.files.base import ContentFile


@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('showtime__movie', 'seat__seat_type', 'showtime__screen__theatre').all()
    total_amount = sum(item.price for item in cart_items)
    return render(request, 'bookings/cart.html', {
        'cart_items': cart_items,
        'total_amount': total_amount
    })


@login_required
def seat_map_view(request, showtime_id: int):
    showtime = get_object_or_404(ShowTime, id=showtime_id)
    seats = Seat.objects.filter(screen=showtime.screen).order_by('row', 'number')
    taken_seat_ids = set(BookingSeat.objects.filter(booking__showtime=showtime).values_list('seat_id', flat=True))
    return render(request, 'bookings/seat_map.html', {
        'showtime': showtime,
        'seats': seats,
        'taken_seat_ids': taken_seat_ids,
    })


@login_required
@transaction.atomic
def add_to_cart_view(request):
    if request.method != 'POST':
        return redirect('bookings:cart')
    showtime_id = request.POST.get('showtime_id')
    seat_ids = request.POST.getlist('seat_ids')
    showtime = get_object_or_404(ShowTime, id=showtime_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    for seat_id in seat_ids:
        seat = get_object_or_404(Seat, id=seat_id)
        # prevent double-book if already in a confirmed booking
        if BookingSeat.objects.filter(booking__showtime=showtime, seat=seat).exists():
            continue
        price = showtime.base_price
        CartItem.objects.get_or_create(cart=cart, showtime=showtime, seat=seat, defaults={'price': price})
    return redirect('bookings:cart')


@login_required
@transaction.atomic
def checkout_view(request):
    cart = get_object_or_404(Cart, user=request.user)
    items = list(cart.items.select_related('seat__seat_type', 'showtime'))
    if request.method == 'POST':
        # confirm availability
        for item in items:
            if BookingSeat.objects.filter(booking__showtime=item.showtime, seat=item.seat).exists():
                return render(request, 'bookings/cart.html', {'error': 'Some seats are no longer available.'})
        total = sum(i.price for i in items)
        booking = Booking.objects.create(user=request.user, showtime=items[0].showtime, total_amount=total)
        for i in items:
            BookingSeat.objects.create(booking=booking, seat=i.seat, price=i.price)
        cart.items.all().delete()
        # generate QR
        data = f"Booking #{booking.id} | {booking.showtime} | User {request.user.username}"
        qr = qrcode.make(data)
        buffer = BytesIO()
        qr.save(buffer, format='PNG')
        booking.qr_image.save(f"ticket_{booking.id}.png", ContentFile(buffer.getvalue()))
        booking.save()
        return redirect('bookings:success', booking_id=booking.id)
    return render(request, 'bookings/checkout.html', {'items': items})


@login_required
def remove_from_cart_view(request, item_id: int):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    return redirect('bookings:cart')


@login_required
def success_view(request, booking_id: int):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    # Handle rating submission
    if request.method == 'POST':
        stars = request.POST.get('stars')
        if stars:
            from reviews.models import MovieRating
            MovieRating.objects.update_or_create(
                user=request.user,
                movie=booking.showtime.movie,
                defaults={'stars': int(stars)}
            )
            messages.success(request, 'Thank you for your rating!')
            return redirect('bookings:success', booking_id=booking_id)
    
    return render(request, 'bookings/success.html', {'booking': booking})
