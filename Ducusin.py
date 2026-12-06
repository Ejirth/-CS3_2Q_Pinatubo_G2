# Ducusin, Kryzchan Gabriel E.

class RecipeBook:
    def __init__(self):
        self.recipes = []

    def add(self, recipe):
        self.recipes.append(recipe)

    def getByTitle(self, title):
        for recipe in self.recipes:
            if recipe.title.lower() == title.lower():
                return recipe

    def getAll(self):
        return self.recipes

    def removeByTitle(self, title):
        for recipe in self.recipes:
            if recipe.title.lower() == title.lower():
                self.recipes.remove(recipe)
                return True
        return False

    def count(self):
        return len(self.recipes)
