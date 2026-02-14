# Project Plan: Phase 2 - Advanced Gemini Integration

## 1. Tool Definition (`api_client.py`)
- [ ] Keep the Ninja API logic, but ensure it is wrapped in a clean function `get_recipe_details(query: str)`.
- [ ] Add a docstring to this function so Gemini knows exactly what it does.

## 2. The Gemini "Brain" (`llm_client.py`)
- [ ] Initialize Gemini 1.5 Flash using `tools=[get_recipe_details]`.
- [ ] **System Prompt**: "You are a Master Chef. When a user asks for recipes, use your tools to find authentic data. If the user asks for multiple recipes (e.g., '3 pastas'), call your tool multiple times. Summarize the results with a chef's flair."

## 3. Advanced UI in Chainlit (`recipe_bot.py`)
- [ ] **Step-by-Step Execution**:
    - When Gemini decides to call a tool, use `cl.Step(name="Ninja API")` to show the user which recipe is being fetched.
- [ ] **Rich Markdown Output**:
    - Use headers (`##`), bolding, and bullet points for ingredients.
    - Format nutrition data into a clean Markdown Table.
- [ ] **Streaming**: Enable token streaming so the chef's commentary appears as it's being "thought."

## 4. Session Memory
- [ ] Initialize `cl.user_session.set("history", [])` on chat start.
- [ ] After every interaction, append both the User message and the Gemini response to this history.
- [ ] Pass the full history to Gemini in the next turn to enable follow-up questions.