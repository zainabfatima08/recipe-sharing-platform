def calculate_nutrition(recipe):
    total = {
        "calories": 0,
        "protein" : 0,
        "carbs"   : 0,
        "fat"     : 0
    }

    for ri in recipe.recipeingredient_set.all():
        factor = ri.quantity /100

        total["calories"] += ri.ingredient.calories_per_100g * factor
        total["protein"]  += ri.ingredeint.protein * factor
        total["carbs"]    += ri.ingredient.carbs * factor
        total["fat"]      += ri.ingredient.fat * factor

    return total