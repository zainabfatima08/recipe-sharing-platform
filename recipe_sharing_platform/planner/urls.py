from django.urls import path
from .views import PlannerListView, PlannerCreateView, ShoppingListView

urlpatterns = [
    path('',          PlannerListView.as_view(),   name = 'planner_list'),
    path('add/',      PlannerCreateView.as_view(), name = 'planner_add'),
    path('shopping/', ShoppingListView.as_view(),  name = 'shopping_list'),
]