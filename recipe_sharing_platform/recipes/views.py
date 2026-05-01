from django.shortcuts import render, redirect, get_object_or_404
from django.views import View

from .models import Recipe
from .forms import RecipeForm
from .services.search import search_recipes
from .services.nutrition import calculate_nutrition

#---------------- lIST VIEW ------------------

class RecipeListView(View):
    def get(self, request):
        query = request.GET.get("q")

        if query:
            recipes = search_recipes(query)
        else:
            recipes = Recipe.objects.all()

        return render(request, "recipes/recipe_list.html", {
            "recipes" : recipes,
        })

#---------------- DETAIL VIEW ------------------

class RecipeDetailView(View):
    def get(self, request):
        form = RecipeForm()

        return render(request, "recipes/recipe_detail.html", {
            "form" : form,
        })

#------------CREATE VIEW-----------------

class RecipeCreateView(View):
    def get(self, request):
        form = RecipeForm()

        return render(request, "recipes/recipe_form.html", {
            "form" : form,
        })

    def post(self, request):
        form = RecipeForm(request.POST)

        if form.is_valid():
            recipe = form.save(commit = False)
            recipe.author = request.user
            recipe.save()

            return redirect("recipe_list")

        return redirect(request, "recipes/recipe_form.html" , {
            "form" : form,
        })

#---------------- DELETE VIEW--------------------

class RecipeDeleteView(View):
    def get(self, request, pk):
        recipe = get_object_or_404(Recipe, pk = pk)

        return render(request, "recipes/recipe_delete.html",{
            "recipe" : recipe,
        })

    def post(self, request):
        recipe = get_object_or_404(Recipe, pk = pk)
        recipe.delete()

        return redirect("recipe_list")