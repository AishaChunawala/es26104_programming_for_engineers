fruit_counts = [45, 120, 78, 95, 60]
largest = fruit_counts[0]

for count in fruit_counts:
    if count > largest:
        largest = count

print("Largest fruit count:", largest)
