# Fridge Raid Breakfast: The $5 Student Recipe Contest — complete recipe, plain text
text = """Fridge Raid Cheesy Egg Scramble
Ingredients (1 serving): 3 large eggs, 30g grated cheddar (1/4 cup), 1/2 tomato chopped, 30g spinach (1 handful), 1 slice bread torn into pieces, 1 tsp butter, salt and pepper.
Steps: 1. Melt butter in a pan on medium heat, add tomato and spinach, cook 2 minutes until spinach wilts. 2. Whisk eggs with salt and pepper, pour into pan, stir gently. 3. When eggs are half set, add bread pieces and cheese, stir 1-2 minutes until eggs are just set and cheese melts. 4. Serve hot straight from the pan.
Protein: about 24g per serving."""
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
print(text)
# End of entry — recipe in /output/entry.txt, 1 to 1000 chars
