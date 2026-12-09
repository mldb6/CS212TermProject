Made my Melina Deinum-Buck for CS212 Term Project, 2026. 
Claude.ai used for debugging and tutoring.

Note from author: This is a school project and not affiliated with OpenRouter or OpenAI. 
I had originally intended to use Claude's API, but it was not working for me, so I switched to OpenRouter using OpenAI's GPT4 model.
I do not want to be affiliated with ChatGPT or OpenAI in any way - I am just using their API to access a language model (AI) for this project.
What I enjoyed most was building something of use for myself, and giving it structure to deliver a recipe in a creative way.

This console app was made out of my own interest in cooking and programming, and I wanted to see if I could make a recipe generator that uses AI to create recipes and change them based on what the user wants.
I often find myself struggling to know what to cook, and now I have an AI assistant to help me with that. 

Recipe Generator - a console app that uses a language model (AI)
to create recipes and change them based on what the user wants.

Requirements- 
-Python
-OpenRouter API key (to test create your own OpenRouter API key at OpenRouter.ai )
    -Test to run in terminal without using your personal API key 

To run use - uv run recipe_generator.py

How it works: (user can skip questions if questions are irrelivant)
1. Ask the user what they want (cuisine, ingredients, meal goals).
2. Send those answers to the AI and print the recipe it writes.
3. Let the user ask for changes ("make it spicier", "no dairy").
4. Let the user save the recipe to a text file.
