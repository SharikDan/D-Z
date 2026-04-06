def scale_recipe(recipe, portions):
    return {ingredient: amound * portions for ingredient, amound in recipe.items()}