from django.db import models


class City(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self) -> str:
        return self.name


class Area(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='areas')
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ('city', 'name')

    def __str__(self) -> str:
        return f"{self.name}, {self.city.name}"
