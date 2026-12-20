def factorial(num: int) -> int:
    if num == 0 or num == 1:
        return 1
    return num * factorial(num - 1)


n = int(input("Enter a non-negative integer: "))
print("Factorial:", factorial(n))
