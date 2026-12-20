def print_reverse() -> None:
    x = int(input())
    if x == 0:
        return
    print_reverse()
    print(x)


print("Enter integers (0 to stop):")
print_reverse()
