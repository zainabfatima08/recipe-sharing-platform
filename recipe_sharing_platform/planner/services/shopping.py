def generate_shopping_list(user):
    plans = user.mealplan_set.all()

    items = {}

    for plan in plans:
        for ri in plan.recipe.recipeingredient_set.all():
            name = ri.ingredient.name
            items[name] = items.get(name, 0) + ri.quantity

        return items