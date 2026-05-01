from django.shortcuts import render, redirect
from django.views import View
from .models import Ingredient
from .forms import IngredientForm

#------------LIST VIEW------------------

class IngredientListView(View):
    def get(self, request):
        ingredients = Ingredient.objects.all()
        return render(request, "ingredients/ingredient_list.html", {
            "ingredients": ingredients,
        })


#------------CREATE VIEW-----------------

class IngredientCreateView(View):
    def get(self, request):
        form = IngredientForm()
        return render(request, "ingredients/ingredient_form.html", {
            "form": form,
        })

    def post(self, request):
        form = IngredientForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("ingredient_list")

        return render(request, "ingredients/ingredient_form.html", {
            "form": form,
        })
