from django.db.models import Q
from recipes.models import Recipe

def search_recipes(query):
    return Recipe.objects.filter(
        Q(title__icontains = query) |
        Q(recipeingredient__ingredient__name__icontains = query)
    ).distinct()