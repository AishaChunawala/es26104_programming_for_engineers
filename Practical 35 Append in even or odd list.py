basket_weight = [10, 15, 22, 33, 40, 27]
even_weight = []
odd_weight = []
for weight in basket_weight:
    if weight % 2 == 0:
        even_weight.append(weight)
    else:
        odd_weight.append(weight)
print("Even Weights:", even_weight)
print("Odd Weights:", odd_weight)

