def check_even_odd(num: int) -> str:
    if num % 2 == 0:
        return "Even"
    return "Odd"


n = int(input("Enter a number: "))
print(check_even_odd(n))
