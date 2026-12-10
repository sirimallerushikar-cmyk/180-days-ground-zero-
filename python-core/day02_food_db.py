protein_per_100g = {
    "soy": 52,
    "chicken": 24,
    "cheese": 17,
    "paneer": 18
}
food = input("food: ").lower().strip()
if food in protein_per_100g:
    grams = int(input("grams: "))
    protein = (protein_per_100g[food] * grams) / 100
    print(f"Protein content: {protein} grams")
else:
    print("Food not found in the database.")
