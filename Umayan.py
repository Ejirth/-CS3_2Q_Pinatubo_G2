# Joaquin Sebastian L. Umayan

class Recipe:
    def __init__(self, title, ingredients, instructions, prep_time, category):
        self.title = title
        self.ingredients = ingredients
        self.instructions = instructions
        self.prep_time = prep_time
        self.category = category

    def __str__(self):
        return f"{self.title} ({self.category} - {self.prep_time})"
