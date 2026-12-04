fruit_prices = [80, 150, 120, 200, 90]

largest = float("-inf")
second_largest = float("-inf")

for price in fruit_prices:
    if price > largest:
        second_largest = largest
        largest = price
    elif price > second_largest and price != largest:
        second_largest = price

print("Second largest fruit price:", second_largest)
