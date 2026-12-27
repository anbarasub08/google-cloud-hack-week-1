print("=" * 55)
print("Day 3: Interactive Input & Output Practice")
print("=" * 55)

print("\n--- Example 1: Personal Introduction ---")

name = input("Enter your name: ").strip()
city = input("Enter your city: ").strip()

print(f"Hello, {name} from {city}! Welcome to Challenge 32.")

print("\n--- Example 2: Age & Type Conversion ---")

age_raw = input("Enter your age (whole number): ").strip()
print(f"Before conversion, age_raw is {age_raw!r} with type {type(age_raw)}")

try:
    age = int(age_raw)
    print(f"After int(), age is {age} with type {type(age)}")
    print(f"In 5 years, you will be {age + 5} years old!")
except ValueError:
    print("Oops! That was not a whole number. Please enter digits like 21 next time.")

print("\n--- Example 3: Simple Calculator ---")

try:
    num1 = float(input("Enter first number: ").strip())
    num2 = float(input("Enter second number: ").strip())

    print(f"Sum        : {num1} + {num2} = {num1 + num2}")
    print(f"Difference : {num1} - {num2} = {num1 - num2}")
    print(f"Product    : {num1} * {num2} = {num1 * num2}")

    if num2 != 0:
        print(f"Quotient   : {num1} / {num2} = {num1 / num2:.2f}")
    else:
        print("Quotient   : Cannot divide by zero.")
except ValueError:
    print("Please enter valid numbers (like 10 or 4.5).")

print("\n--- Example 4: Study Check-in (Boolean) ---")

ready_answer = input("Are you ready for Day 4 logic exercises? (yes/no): ").strip().lower()
is_ready = ready_answer in {"yes", "y"}

print(f"is_ready = {is_ready} (type: {type(is_ready)})")
print("Keep going—small daily practice builds real confidence!")
