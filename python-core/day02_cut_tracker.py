soy_info = [345, 52]
egg_info = [72, 6]
chicken_info = [120, 24]
cheese_info = [60, 3.4]

soy_qty = float(input("Enter the quantity of soy (in grams): "))
egg_qty = float(input("Enter the quantity of eggs (in grams): "))
chicken_qty = float(input("Enter the quantity of chicken (in grams): "))
cheese_qty = float(input("Enter the quantity of cheese (in grams): "))

total_calories = 2000 - (soy_qty * soy_info[0] + egg_qty * egg_info[0] + chicken_qty * chicken_info[0] + cheese_qty * cheese_info[0])
total_protein = (soy_qty * soy_info[1] + egg_qty * egg_info[1] + chicken_qty * chicken_info[1] + cheese_qty * cheese_info[1])
print("Total calories left for the day:", total_calories)
print("Total protein intake for the day:", total_protein)
