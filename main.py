# Eiiezer Marc U. Espiritu
from Umayan import Recipe
from Ducusin import RecipeBook

book = RecipeBook()

while True:
    print("\n=== RECIPE BOOK MENU ===")
    print("1. Add a recipe (add)")
    print("2. Find a recipe (get)")
    print("3. View all recipes (get all)")
    print("4. Remove a recipe (remove)")
    print("5. Count total recipes (count)")
    print("6. Exit")

    choice = input("\nWhat would you like to do? ").strip().lower()

    if choice in ["1", "add"]:
        title = input("Recipe Title: ")
        ingredients = input("Ingredients (comma-separated): ")
        instructions = input("Cooking Instructions: ")
        prep_time = input("Prep/Cook Time (e.g., 30 mins): ")
        category = input("Category (e.g., Breakfast, Dessert, Main): ")

        new_recipe = Recipe(title, ingredients, instructions, prep_time, category)
        book.add(new_recipe)
        print(f"\n'{title}' has been added to the recipe book!")

    elif choice in ["2", "get"]:
        search_title = input("Enter the recipe title to search: ")
        recipe = book.getByTitle(search_title)

        if recipe:
            print("\n--- Recipe Details ---")
            print(f"Title:        {recipe.title}")
            print(f"Category:     {recipe.category}")
            print(f"Prep Time:    {recipe.prep_time}")
            print(f"Ingredients:  {recipe.ingredients}")
            print(f"Instructions: {recipe.instructions}")
        else:
            print(f"\nNo recipe found with the title '{search_title}'.")

    elif choice in ["3", "get all"]:
        all_recipes = book.getAll()
        if not all_recipes:
            print("\nThe recipe book is currently empty.")
        else:
            print("\n--- All Recipes ---")
            for r in all_recipes:
                print(f"- {r}")

    elif choice in ["4", "remove"]:
        remove_title = input("Enter the recipe title to remove: ")
        if book.removeByTitle(remove_title):
            print(f"\n'{remove_title}' was successfully removed.")
        else:
            print(f"\nCould not remove: '{remove_title}' was not found.")

    elif choice in ["5", "count"]:
        print(f"\nTotal recipes in book: {book.count()}")

    elif choice in ["6", "exit"]:
        print("\nExiting Recipe Book. Goodbye!")
        break

    else:
        print("\nInvalid option. Please choose from the menu.")
