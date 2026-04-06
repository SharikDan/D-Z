from calculator import scale_recipe
from recipes import get_recipe

def main():
    dish = input("Введите название блюда (паста, салат, бутерброд): ")
    recipe = get_recipe(dish)

    if recipe is None:
        print("Такого рецепта нет.")
        return

    portions = int(input("Сколько порций вы хотите? "))
    scaled = scale_recipe(recipe, portions)

    print(f'\nИнгредиенты на {portions} порций:')
    for ingredient, amound in scaled.items():
        print(f"- {ingredient} : {amound} г")

main()