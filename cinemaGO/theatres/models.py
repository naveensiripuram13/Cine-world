from django.db import models
from locations.models import City, Area


class Theatre(models.Model):
    name = models.CharField(max_length=200)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    area = models.ForeignKey(Area, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f"{self.name} - {self.area}"


class SeatType(models.Model):
    name = models.CharField(max_length=50)  # Silver/Gold/Balcony
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self) -> str:
        return f"{self.name} ({self.price})"


class Screen(models.Model):
    theatre = models.ForeignKey(Theatre, on_delete=models.CASCADE, related_name='screens')
    name = models.CharField(max_length=50)

    def __str__(self) -> str:
        return f"{self.theatre.name} - {self.name}"


class Seat(models.Model):
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE, related_name='seats')
    row = models.CharField(max_length=5)
    number = models.PositiveIntegerField()
    seat_type = models.ForeignKey(SeatType, on_delete=models.PROTECT)

    class Meta:
        unique_together = ('screen', 'row', 'number')

    def __str__(self) -> str:
        return f"{self.screen} - {self.row}{self.number}"
