from django.contrib import admin
from .models import Recipe, RecipeIngredient

#----------------- RECIPE ADMIN -------------------

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display  = ("title", "author", "created_at", "is_forked")
    list_filter   = ("is_forked", "created_at")
    search_fields = ("title", "description", "author__username")
    ordering      = ("-created_at",)

#----------- RECIPE INGREDIENT ADMIN---------------

@admin.register(RecipeIngredient)
class RecipeIngredientAdmin(admin.ModelAdmin):
    list_display        = ("recipe", "ingredient", "quantity", "unit")
    search_fields       = ("recipe__title", " ingredient__name")
    list_select_related = ("recipe", "ingredient")





