from django import forms
from .models import Recipe, RecipeIngredient

#----------------- RECIPE FORM ------------------

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ["title", "description", "instructions"]

#--------------- RECIPE INGREDIENT FORM ---------
class RecipeIngredientForm(forms.ModelForm):
    class Meta:
        model = RecipeIngredient
        fields = ["ingredient", "quantity", "unit"]