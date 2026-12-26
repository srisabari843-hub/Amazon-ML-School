def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"


def number_sign(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    return "Zero"


def sum_to_n(n):
    total = 0
    for value in range(1, n + 1):
        total += value
    return total


def multiplication_table(number):
    return [f"{number} x {i} = {number * i}" for i in range(1, 11)]


def count_vowels(text):
    vowels = set("aeiou")
    count = 0
    for character in text.lower():
        if character in vowels:
            count += 1
    return count


if __name__ == "__main__":
    print("1. 14 is", even_or_odd(14))
    print("2. -5 is", number_sign(-5))
    print("3. Sum from 1 to 5:", sum_to_n(5))
    print("4. Table of 3:")
    for line in multiplication_table(3):
        print(line)
    print("5. Vowels in 'Amazon':", count_vowels("Amazon"))
