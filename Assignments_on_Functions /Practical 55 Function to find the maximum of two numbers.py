def max_of_two(x: float, y: float) -> float:
    if x >= y:
        return x
    return y


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Maximum:", max_of_two(a, b))
