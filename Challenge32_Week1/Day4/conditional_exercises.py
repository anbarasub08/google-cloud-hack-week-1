print("--- 1. Simple if Statement ---")

temperature = 32
if temperature >= 30:
    print(f"Temperature is {temperature}°C -> Stay hydrated!")

print("\n--- 2. if-else: Even or Odd ---")

sample_number = 7
if sample_number % 2 == 0:
    print(f"Number {sample_number} is Even ({sample_number} % 2 = 0).")
else:
    print(f"Number {sample_number} is Odd ({sample_number} % 2 = {sample_number % 2}).")

print("\n--- 3. if-elif-else: Positive, Negative, or Zero ---")

check_value = -5
if check_value > 0:
    print(f"Number {check_value} is Positive.")
elif check_value < 0:
    print(f"Number {check_value} is Negative.")
else:
    print(f"Number {check_value} is Zero.")

print("\n--- 4. if-elif-else: Grade Checker ---")

score = 82
if score >= 90:
    grade = "A (Excellent!)"
elif score >= 80:
    grade = "B (Good job!)"
elif score >= 70:
    grade = "C (Solid work!)"
elif score >= 50:
    grade = "D (Passed — keep practicing!)"
else:
    grade = "F (Review the lesson and try again!)"

print(f"Score {score} -> Grade: {grade}")

print("\n--- 5. Logic Problem: Largest of Three Numbers ---")

n1, n2, n3 = 12, 27, 19
if n1 >= n2 and n1 >= n3:
    largest = n1
elif n2 >= n1 and n2 >= n3:
    largest = n2
else:
    largest = n3

print(f"Numbers: {n1}, {n2}, {n3} -> Largest is {largest}.")

print("\n--- 6. Try It Yourself ---")

user_input = input("Enter any whole number to check (or press Enter to skip): ").strip()
if user_input == "":
    print("Skipped interactive input. Re-run anytime to test your own numbers!")
else:
    try:
        user_num = int(user_input)
        parity = "Even" if user_num % 2 == 0 else "Odd"

        if user_num > 0:
            sign = "Positive"
        elif user_num < 0:
            sign = "Negative"
        else:
            sign = "Zero"

        print(f"{user_num} is {parity} and {sign}!")
    except ValueError:
        print("Invalid input: please enter a whole number like -4, 0, or 15.")
