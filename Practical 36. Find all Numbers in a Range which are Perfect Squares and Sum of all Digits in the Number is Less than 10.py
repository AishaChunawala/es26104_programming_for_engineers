import math

start = 1
end = 100
matching_numbers = []

for num in range(start, end + 1):
    root = math.isqrt(num)
    if root * root == num:
        digit_sum = sum(int(digit) for digit in str(num))
        if digit_sum < 10:
            matching_numbers.append(num)

print("Matching numbers:", matching_numbers)