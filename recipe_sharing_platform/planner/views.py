from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from .models import MealPlan
from recipes.models import Recipe
from .services.shopping import generate_shopping_list

#------------ LIST VIEW ------------------------

@method_decorator(login_required, name = 'dispatch')
class PlannerListView(View):
    def get(self, request):
        plans = MealPlan.objects.filter(user = request.user)

        return render(request, "planner/planner_list.html", {
            "plans" : plans
        })

#---------------- CREATE VIEW ---------------------------

@method_decorator(login_required, name = 'dispatch')

class PlannerCreateView(View):
    def get(self, request):
        recipes = Recipe.objects.all()

        return render(request, "planner/planner_form.html", {
            "recipes" : recipes,
        })

    def post(self, request):
        date = request.POST.get("date")
        recipe_id = request.POST.get("recipe")

        MealPlan.objects.create(
            user = request.user,
            date = date,
            recipe_id = recipe_id,
        )

        return redirect("planner_list")

#------------------- SHOPPING LIST VIEW -----------------------------

@method_decorator(login_required, name = "dispatch")
class ShoppingListView(View):
    def get(self, request):
        items = generate_shopping_list(request.user)

        return render(request, "planner/shopping_list.html", {
            "items" : items,
        })


