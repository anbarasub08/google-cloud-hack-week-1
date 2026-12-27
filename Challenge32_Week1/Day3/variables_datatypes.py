print("=== 1. VARIABLES AND DATA TYPES ===")

learner_name = "Alex"
program_name = "Challenge 32: Google Cloud AI Hackathon"
week_number = 1
total_days = 5
hours_studied_per_day = 2.5
target_accuracy = 95.0
is_beginner = True
github_pushed = False

print(f"learner_name          = {learner_name!r} -> {type(learner_name)}")
print(f"program_name          = {program_name!r} -> {type(program_name)}")
print(f"week_number           = {week_number} -> {type(week_number)}")
print(f"total_days            = {total_days} -> {type(total_days)}")
print(f"hours_studied_per_day = {hours_studied_per_day} -> {type(hours_studied_per_day)}")
print(f"target_accuracy       = {target_accuracy} -> {type(target_accuracy)}")
print(f"is_beginner           = {is_beginner} -> {type(is_beginner)}")
print(f"github_pushed         = {github_pushed} -> {type(github_pushed)}")

print("\n=== 2. STRING OPERATIONS ===")

greeting = "Hello, " + learner_name + "!"
print("Concatenation :", greeting)
print("Uppercase     :", greeting.upper())
print("Length (chars):", len(greeting))
print("Repeated line :", "-" * 20)

print("\n=== 3. TYPE CONVERSION ===")

age_text = "22"
price_text = "49.99"
score_number = 18

age_int = int(age_text)
print(f"int('22')    = {age_int} ({type(age_int)}) -> next year: {age_int + 1}")

price_float = float(price_text)
print(f"float('49.99') = {price_float} ({type(price_float)}) -> with tax: {price_float * 1.1:.2f}")

score_message = "Baseline quiz max is " + str(score_number + 2)
print("str() example  :", score_message)

print(f"bool(0)      = {bool(0)}")
print(f"bool(1)      = {bool(1)}")
print(f"bool('')     = {bool('')}")
print(f"bool('AI')   = {bool('AI')}")

print("\n=== 4. ARITHMETIC OPERATORS ===")

a = 10
b = 3

print(f"a = {a}, b = {b}")
print(f"Addition       (a + b)  = {a + b}")
print(f"Subtraction    (a - b)  = {a - b}")
print(f"Multiplication (a * b)  = {a * b}")
print(f"Division       (a / b)  = {a / b:.2f}")
print(f"Floor Division (a // b) = {a // b}")
print(f"Remainder      (a % b)  = {a % b}")
print(f"Power          (a ** b) = {a ** b}")

print("\n=== 5. MINI EXAMPLE: WEEKLY STUDY PLAN ===")

total_weekly_hours = total_days * hours_studied_per_day
total_weekly_minutes = int(total_weekly_hours * 60)

print(f"Days in Week 1     : {total_days}")
print(f"Hours per day      : {hours_studied_per_day}")
print(f"Total weekly hours : {total_weekly_hours} hours ({total_weekly_minutes} minutes)")
