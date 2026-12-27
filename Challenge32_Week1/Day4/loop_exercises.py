print("--- 1. for Loop: Counting 1 to 5 ---")

for num in range(1, 6):
    print(num, end=" ")
print()

print("\n--- 2. Multiplication Table (for 5) ---")

table_of = 5
for i in range(1, 11):
    print(f"{table_of} x {i} = {table_of * i}")

print("\n--- 3. Sum of First 10 Natural Numbers ---")

n = 10
total = 0
for i in range(1, n + 1):
    total += i

print(f"Sum of numbers from 1 to {n} = {total}")

print("\n--- 4. while Loop: Countdown ---")

count = 5
while count > 0:
    print(f"{count}...", end=" ")
    count -= 1
print("Go!")

print("\n--- 5. while Loop: Sum of Even Numbers (1 to 10) ---")

current = 1
even_sum = 0
even_list = []

while current <= 10:
    if current % 2 == 0:
        even_list.append(str(current))
        even_sum += current
    current += 1

print(f"Even numbers: {', '.join(even_list)} -> Sum = {even_sum}")

print("\n--- 6. Simple Logic: Star Triangle Pattern ---")

rows = 4
for row in range(1, rows + 1):
    print("*" * row)

print("\n--- 7. Simple Logic: Mini FizzBuzz (1 to 15) ---")

results = []
for number in range(1, 16):
    if number % 3 == 0 and number % 5 == 0:
        results.append("FizzBuzz")
    elif number % 3 == 0:
        results.append("Fizz")
    elif number % 5 == 0:
        results.append("Buzz")
    else:
        results.append(str(number))

print(", ".join(results))
