# Recipe Viewer App

# Step 1: Load Recipes from File
def load_recipes(file_path):
    try:
        with open(file_path, "r") as file:
            content = file.read()
            recipes = content.split("\n\n")
            recipe_dict = {}
            for recipe in recipes:
                lines = recipe.split("\n")
                if len(lines) >= 3:
                    name = lines[0].strip()
                    ingredients = lines[1].replace('Ingredients: ', '').strip()
                    instructions = lines[2].replace('Instructions: ', '').strip()
                    recipe_dict[name] = {"ingredients": ingredients, "instructions": instructions}
            return recipe_dict
    except FileNotFoundError:
        print("File not found.")
        return {}

# Step 2: Save Recipes to File
def save_recipes(file_path, recipes):
    with open(file_path, "w") as file:
        for name, info in recipes.items():
            file.write(f"{name}\nIngredients: {info['ingredients']}\nInstructions: {info['instructions']}\n\n")

# Step 3: Display Recipe Menu
def show_menu():
    print("\n--- Recipe Viewer Menu ---")
    print("1. View Recipe by Name")
    print("2. List All Recipes")
    print("3. Find Recipes by Ingredients")
    print("4. Add New Recipe")
    print("5. Exit")

# Step 4: Display Recipe Details
def view_recipe(recipes):
    name = input("Enter the name of the recipe: ").strip()
    if name in recipes:
        print(f"\n--- Recipe {name} Details ---")
        print(f"Ingredients: {recipes[name]['ingredients']}")
        print(f"Instructions: {recipes[name]['instructions']}")
    else:
        print("Recipe not found.")

# Step 5: Find by Ingredients
def find_by_ingredients(recipes):
    user_ingredients = input("Enter ingredients separated by commas: ").lower().replace(" ", "").split(",")
    matches = []
    for name, info in recipes.items():
        recipe_ings = [ing.lower().replace(" ", "") for ing in info['ingredients'].split(",")]
        if all(ing in recipe_ings for ing in user_ingredients):
            matches.append(name)
    if matches:
        print("\nRecipes you can make:")
        for name in matches:
            print(name)
    else:
        print("No recipes found with those ingredients.")

# Step 6: Add New Recipe
def add_recipe(recipes):
    name = input("Enter recipe name: ").strip()
    ingredients = input("Enter ingredients separated by commas: ").strip()
    instructions = input("Enter instructions: ").strip()
    recipes[name] = {"ingredients": ingredients, "instructions": instructions}
    print("Recipe added successfully!")

# Step 7: Main Program
recipe_file = "recipes.txt"
recipes = load_recipes(recipe_file)

while True:
    show_menu()
    choice = input("Enter your choice (1/2/3/4/5): ")
    if choice == '1':
        view_recipe(recipes)
    elif choice == '2':
        print("\n--- All Recipes ---")
        for name in recipes:
            print(name)
    elif choice == '3':
        find_by_ingredients(recipes)
    elif choice == '4':
        add_recipe(recipes)
        save_recipes(recipe_file, recipes)
    elif choice == '5':
        print("Exiting the program.")
        # Ensure latest changes are saved
        save_recipes(recipe_file, recipes)
        break
    else:
        print("Invalid choice. Please try again.")