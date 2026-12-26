name = input("Enter student name: ").strip()
mark1 = float(input("Enter first mark: "))
mark2 = float(input("Enter second mark: "))

average = (mark1 + mark2) / 2

student_name = name
total_marks = mark1 + mark2
is_pass = average >= 40

print("\n--- Student Result ---")
print(f"Name: {student_name}")
print(f"First mark: {mark1}")
print(f"Second mark: {mark2}")
print(f"Total: {total_marks}")
print(f"Average: {average:.1f}")
print(f"Passed: {is_pass}")

print("\n--- Data Types ---")
print(type(student_name).__name__)
print(type(total_marks).__name__)
print(type(average).__name__)
print(type(is_pass).__name__)
