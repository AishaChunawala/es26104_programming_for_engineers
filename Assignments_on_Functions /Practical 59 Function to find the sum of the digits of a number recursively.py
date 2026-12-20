def sum_of_digits(num: int) -> int:
    num = abs(num)
    if num < 10:
        return num
    return (num % 10) + sum_of_digits(num // 10)


n = int(input("Enter an integer: "))
print("Sum of digits:", sum_of_digits(n))
