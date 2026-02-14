import requests
import os
from dotenv import load_dotenv

load_dotenv()

class RecipeClient:
    def __init__(self):
        self.api_key = os.getenv("NINJA_API_KEY")
        self.api_url = "https://api.api-ninjas.com/v1/recipe"
        if not self.api_key:
            print("Warning: NINJA_API_KEY is not set.")

    def format_ingredients(self, ing_list):
        """
        Formats the ingredients list.
        Iterates through ingredient objects if available, otherwise handles strings.
        Output format: {quantity} {unit} {name}
        """
        formatted = []
        if isinstance(ing_list, list):
            for ing in ing_list:
                # Expecting dict based on plan
                if isinstance(ing, dict):
                    quantity = ing.get('quantity', '')
                    unit = ing.get('unit', '')
                    name = ing.get('name', '')
                    formatted.append(f"{quantity} {unit} {name}".strip())
                elif isinstance(ing, str):
                    formatted.append(ing.strip())
        elif isinstance(ing_list, str):
            # Fallback if API returns a single string
            formatted = [i.strip() for i in ing_list.split('|')]
        return formatted

    def format_nutrition(self, nut_dict):
        """
        Extracts Calories, Protein, and Total Fat.
        Rounds values to 1 decimal place.
        """
        if not nut_dict or not isinstance(nut_dict, dict):
            return {}

        formatted = {}
        # Mapping common keys to expected output
        keys_map = {
            'calories': 'Calories',
            'protein': 'Protein', # verifying key names might be needed, commonly 'protein_g'
            'protein_g': 'Protein',
            'total_fat': 'Total Fat',
            'fat_total_g': 'Total Fat'
        }

        # Extract and format
        # Check for both 'protein' and 'protein_g' etc.
        
        val_cal = nut_dict.get('calories')
        if val_cal is not None:
             formatted['Calories'] = round(float(val_cal), 1)

        val_prot = nut_dict.get('protein_g') or nut_dict.get('protein')
        if val_prot is not None:
            formatted['Protein'] = f"{round(float(val_prot), 1)}g"

        val_fat = nut_dict.get('fat_total_g') or nut_dict.get('total_fat')
        if val_fat is not None:
            formatted['Total Fat'] = f"{round(float(val_fat), 1)}g"
            
        return formatted

    def fetch_recipes(self, query):
        """
        Executes GET request with headers X-Api-Key.
        Returns a list of parsed dictionaries.
        """
        headers = {'X-Api-Key': self.api_key}
        try:
            response = requests.get(self.api_url, headers=headers, params={'query': query})
            response.raise_for_status()
            data = response.json()
            
            recipes = []
            for item in data:
                # Parse structure
                parsed_recipe = {
                    'title': item.get('title', 'Unknown Recipe'),
                    'servings': item.get('servings', 'N/A'),
                    'formatted_ingredients': self.format_ingredients(item.get('ingredients')),
                    'formatted_instructions': item.get('instructions', ''),
                    'nutrition': self.format_nutrition(item.get('nutrition_info')) # Assuming this key exists per user plan context, if not it returns empty dict
                }
                recipes.append(parsed_recipe)
            return recipes

        except Exception as e:
            print(f"Error fetching recipes: {e}")
            return []

    @staticmethod
    def get_recipe_details(query: str):
        """
        Searches for recipes based on a query string.
        
        Args:
            query (str): The name of the dish or ingredient to search for (e.g., "pasta", "chicken curry").
            
        Returns:
            list: A list of dictionaries, where each dictionary represents a recipe containing:
                  - title (str): The name of the recipe.
                  - servings (str): The yield of the recipe.
                  - formatted_ingredients (list): A list of ingredients.
                  - formatted_instructions (str): The preparation instructions.
                  - nutrition (dict): Nutrition information (Calories, Protein, Fat).
        """
        client = RecipeClient()
        return client.fetch_recipes(query)
