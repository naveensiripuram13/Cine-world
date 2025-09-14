from django.db import models
from theatres.models import Screen


class Language(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self) -> str:
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    duration_minutes = models.PositiveIntegerField(default=120)
    poster = models.ImageField(upload_to='posters/', blank=True)
    release_date = models.DateField(null=True, blank=True)

    def __str__(self) -> str:
        return self.title


class ShowTime(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='showtimes')
    screen = models.ForeignKey(Screen, on_delete=models.CASCADE, related_name='showtimes')
    start_at = models.DateTimeField()
    base_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['start_at']

    def __str__(self) -> str:
        return f"{self.movie.title} @ {self.screen} - {self.start_at}"
