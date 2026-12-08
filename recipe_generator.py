import os
import sys

import openai
from openai import OpenAI

#this is to load the API key from the .env file, so I did not have to hardcode it into the py file. 
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not API_KEY:
    print("No API key found.")
    print("In PowerShell, run this first (with your real key):")
    print('  $env:OPENROUTER_API_KEY="your-key-here"')
    sys.exit(1)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
)

MODEL = "openai/gpt-4o-mini"

# This tells the AI how to behave. It is sent with every request.
SYSTEM_PROMPT = (
    "You should use a metaphor or simile to describe the recipe in a fun and creative way. "
    "You are here to help the user create recipes out of the ingredients they have on hand. "
    "You are a friendly home-cooking assistant. "
    "When asked for a recipe, always give: a recipe title, a short "
    "You should use british verbiage and spelling."
    "ingredient list with amounts, and numbered step-by-step instructions. "
    "Keep the steps simple and clear for a beginner cook. "
    "When the user asks for a change, rewrite the whole recipe with the change applied."
)

# ---------------------------------------------------------------
# FUNCTIONS
# ---------------------------------------------------------------
def ask_ai(messages):
    full_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages

    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=1500,
        messages=full_messages,
    )
    return response.choices[0].message.content


def get_user_preferences():
   # Ask the user for their preferences and return a string that describes them.
    print("\nDon't know what to cook? No problem! Let's make a recipe! Press Enter to skip any question.\n")
    cuisine = input("Is there a certain type of cuisine you're in the mood for? (e.g. Italian, Thai, Mexican, American): ").strip()
    ingredients = input("2. What ingredients do you have? (e.g. fruit, meat, rice, spinach...): ").strip()
    goals = input("3. What are you looking for? (e.g. quick, healthy, filling, creative...): ").strip()
    allergies = input("4. Are there any dietary restrictions or allergies I should be made aware of? ").strip()

    #with this definition and function, the AI will structure a response around the user input.
    request = "Please create a recipe for me."
    if cuisine:
        request += f" Cuisine: {cuisine}."
    if ingredients:
        request += f" Ingredients I have: {ingredients}."
    if goals:
        request += f" What I'm looking for: {goals}."
    if allergies:
        request += f" Dietary restrictions or allergies: {allergies}."
    return request


def save_recipe(recipe_text):
  #this will allow user to save the recipe to a text file. 
    # "a" means append: new recipes get added to the end of the file.
    with open("saved_recipes.txt", "a", encoding="utf-8") as file:
        file.write(recipe_text)
        file.write("\n\n" + "=" * 50 + "\n\n")
    print("\nSaved to saved_recipes.txt!")


def recipe_session():
    """Run one recipe from start to finish, including any changes."""
    # The "messages" list is the conversation. Keeping it lets the AI
    # remember the recipe when the user asks for a change.
    messages = []

    first_request = get_user_preferences()
    messages.append({"role": "user", "content": first_request})

    print("\nCooking up a recipe...\n")
    recipe = ask_ai(messages)
    messages.append({"role": "assistant", "content": recipe})
    print(recipe)

    # Keep showing the menu until the user is done with this recipe.
    while True:
        print("\nWhat would you like to do?")
        print("  1. Change the recipe")
        print("  2. Save the recipe")
        print("  3. Start a new recipe")
        print("  4. Quit")
        choice = input("Enter 1, 2, 3, or 4: ").strip()

        if choice == "1":
            change = input("\nWhat would you like to change? (e.g. make it spicier): ").strip()
            if change:
                messages.append({"role": "user", "content": change})
                print("\nUpdating the recipe...\n")
                recipe = ask_ai(messages)
                messages.append({"role": "assistant", "content": recipe})
                print(recipe)
        elif choice == "2":
            save_recipe(recipe)
        elif choice == "3":
            return True   # True means "start over"
        elif choice == "4":
            return False  # False means "stop the program"
        else:
            print("Please enter 1, 2, 3, or 4.")


# ---------------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------------
def main():
    print("                                       Welcome to the AI Recipe Generator!")

    keep_going = True
    while keep_going:
        try:
            keep_going = recipe_session()
        except openai.OpenAIError as error:
            # This catches problems like a wrong key or no internet.
            print(f"\nSomething went wrong talking to the AI: {error}")
            break

    print("\nHappy cooking! Thank you for using my AI Recipe Generator.")


# This line means: only run main() if this file is run directly.
if __name__ == "__main__":
    main()
