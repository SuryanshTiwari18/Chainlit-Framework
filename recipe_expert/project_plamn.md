# Project Plan: RecipeExpert Bot (Ninja API Fresh Build)

## 1. Environment & Setup
- [ ] Create a new directory named `recipe_expert`.
- [ ] Create a `.env` file with: `NINJA_API_KEY=your_key_here`.
- [ ] Create `requirements.txt` with: `chainlit`, `requests`, `python-dotenv`.

## 2. API & Data Handling (`api_client.py`)
- [ ] Create a class `RecipeClient` to handle requests to `https://api.api-ninjas.com/v1/recipe`.
- [ ] **Method: format_ingredients(ing_list)**: 
    - Iterate through the ingredient objects.
    - Format as: `{quantity} {unit} {name}` (e.g., "2 tablespoon Oil").
- [ ] **Method: format_nutrition(nut_dict)**:
    - Extract Calories, Protein, and Total Fat.
    - Round values to 1 decimal place.
- [ ] **Method: fetch_recipes(query)**:
    - Execute GET request with headers `X-Api-Key`.
    - Return a list of parsed dictionaries containing: title, servings, formatted_ingredients (list), and formatted_instructions (string).

## 3. The Chat Interface (`recipe_bot.py`)
- [ ] **Persona**: Initialize a professional "Culinary AI Assistant" persona.
- [ ] **Workflow**:
    1. Greeting: "Hi! I'm RecipeExpert. What dish or ingredient are you looking for today?"
    2. Store the response in `cl.user_session.set("query", message.content)`.
    3. Call the `api_client`.
- [ ] **UI Formatting**:
    - Use `cl.Step` to show a "Searching for the best [dish] recipes..." status.
    - Output the result using Markdown:
        - `## [Title]`
        - `*Yields: [Servings]*`
        - `### 🛒 Ingredients` (Bullet points)
        - `### 👨‍🍳 Instructions` (Numbered list)
        - `### 📊 Nutrition (per serving)` (Quote block)

## 4. Interaction Logic
- [ ] Implement a "Search Again" prompt after displaying results.
- [ ] Handle "Restart" command to clear session and return to the initial greeting.
- [ ] Ensure the script handles empty results from the API gracefully (e.g., "I couldn't find any recipes for [query]. Try another dish?").