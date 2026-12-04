items = [10, 20, 10, 30, 40, 20, 50]
unique_items = []

for item in items:
    if item not in unique_items:
        unique_items.append(item)

print("List without duplicates:", unique_items)

