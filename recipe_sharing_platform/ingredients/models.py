from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length = 100, unique = True)
    calories_per_100g = models.FloatField(default = 0)

    protein   = models.FloatField(default = 0)
    carbs     = models.FloatField(default = 0)
    fat       = models.FloatField(default = 0)

    def __str__(self):
        return self.name
