from django.urls import path
from .views import IngredientListView, IngredientCreateView

urlpatterns = [
    path("",        IngredientListView.as_view(),   name = "ingredient_list"),
    path("create/", IngredientCreateView.as_view(), name = "ingredient_create"),
]