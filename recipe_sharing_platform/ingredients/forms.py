from django import forms
from .models import Ingredient


class IngredientForm(forms.ModelForm):
    class Meta:
        model  = Ingredient
        fields = ["name", "calories_per_100g", "protein", "carbs", "fat"]
