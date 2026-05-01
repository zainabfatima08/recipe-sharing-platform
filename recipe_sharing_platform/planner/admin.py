from django.contrib import admin
from .models import MealPlan

@admin.register(MealPlan)
class MealPlanAdmin(admin.ModelAdmin):
    list_display  = ("user", "date", "recipe")
    list_filter   = ("date",)
    search_fields = ("user__username", "recipe__title")