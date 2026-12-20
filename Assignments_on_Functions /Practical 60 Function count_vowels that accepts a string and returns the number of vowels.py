def count_vowels(text: str) -> int:
    vowels = set("aeiouAEIOU")
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


s = input("Enter a string: ")
print("Vowel count:", count_vowels(s))
