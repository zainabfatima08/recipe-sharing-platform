from django.db import models
from django.contrib.auth.models import User

from ingredients.models import Ingredient


# from ingredients.models import Ingredient

#---------------- RECIPE MODEL --------------------

class Recipe(models.Model):
    title = models.CharField(max_length = 100)
    description = models.TextField(blank = True)
    instructions = models.TextField()
    author = models.ForeignKey(User, on_delete = models.CASCADE)
    created_at   = models.DateTimeField(auto_now_add = True)
    is_forked    = models.BooleanField(default = False)
    parent       = models.ForeignKey('self', null = True,
                                     blank = True, on_delete = models.SET_NULL)

    def __str__(self):
        return self.title

#-------------- RECIPE INGREDIENT MODEL--------------

class RecipeIngredient(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete = models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete = models.CASCADE)

    quantity = models.FloatField()
    unit = models.CharField(max_length = 50)

    def __str__(self):
        return f"{self.recipe.title} - {self.ingredient.name}"

