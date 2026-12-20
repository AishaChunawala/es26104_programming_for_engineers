def greet_user(name: str) -> None:
    print(f"Hello, {name}! Welcome aboard.")


username = input("Enter your name: ")
greet_user(username)
