def voting_eligibility(age):
    return age >= 18


def largest_of_three(a, b, c):
    largest = a
    if b > largest:
        largest = b
    if c > largest:
        largest = c
    return largest


def sum_even_to_n(n):
    total = 0
    for number in range(2, n + 1, 2):
        total += number
    return total


def countdown(n):
    result = []
    while n >= 1:
        result.append(n)
        n -= 1
    return result


def digit_count(number):
    number = abs(number)
    if number == 0:
        return 1
    count = 0
    while number > 0:
        count += 1
        number //= 10
    return count


if __name__ == "__main__":
    print("1. Age 20 eligible:", voting_eligibility(20))
    print("2. Largest of 12, 7, 19:", largest_of_three(12, 7, 19))
    print("3. Sum of even numbers up to 10:", sum_even_to_n(10))
    print("4. Countdown from 5:", countdown(5))
    print("5. Digits in 50231:", digit_count(50231))
