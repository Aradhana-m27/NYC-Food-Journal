from django.db import models


class FoodStore(models.Model):
    name = models.CharField(max_length=120)
    neighborhood = models.CharField(max_length=80)
    image = models.CharField(max_length=120)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name