import os
from google import genai
from google.genai import types
from api_client import RecipeClient
from dotenv import load_dotenv

load_dotenv()

class LLMClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Error: GEMINI_API_KEY not found.")
        
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"
        # Tool definition
        self.tools = [RecipeClient.get_recipe_details]
        # Map function names to callables for execution
        self.tool_map = {
            'get_recipe_details': RecipeClient.get_recipe_details
        }
        
        self.system_instruction = """
You are a Master Chef. When a user asks for recipes, use your tools to find authentic data. 
If the user asks for multiple recipes (e.g., '3 pastas'), call your tool multiple times with different specific queries to get distinct results. 

**Formatting Rules**:
- You MUST use Markdown headers (e.g., `## Recipe Name`) for each recipe.
- You MUST use bullet points for lists of ingredients or features.
- You MUST use bold text for key details like **Yields** or **Nutrition**.
- Do NOT output a plain block of text. Structure the response clearly.

Summarize the results with a chef's flair, but keep the data structured.
Always use the tools to get recipe data; do not make up recipes.
"""

    def create_chat(self):
        """Creates a new chat session."""
        return self.client.chats.create(
            model=self.model,
            config=types.GenerateContentConfig(
                tools=self.tools,
                system_instruction=self.system_instruction,
                temperature=0.7,
                automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True) # key change: disable auto to handle in UI
            )
        )
