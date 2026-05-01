from django.contrib import admin
from .models import Ingredient

@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display  = ('name', 'calories_per_100g', 'protein', 'carbs', 'fat')
    search_fields = ('name',)
