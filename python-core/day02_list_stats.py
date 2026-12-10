weights = [89.0, 88.6, 88.2, 88.5, 87.9, 87.6]

for w in weights:
    average = sum(weights) / len(weights)
    print(round(average))

smallest = weights[0]
for w in weights:
    if w < smallest:
        smallest = w
print(smallest)

largest = weights[0]
for w in weights:
    if w > largest:
        largest = w
print(largest)
