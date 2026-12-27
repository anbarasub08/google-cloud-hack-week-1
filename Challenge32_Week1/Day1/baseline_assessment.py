PYTHON_QUESTIONS = [
    {
        "prompt": "Which function is used to display text on the screen in Python?",
        "options": ["A) echo()", "B) print()", "C) display()", "D) show()"],
        "answer": "B",
        "explanation": "print() outputs text or values to the terminal/console.",
    },
    {
        "prompt": "Which of the following is a valid variable name in Python?",
        "options": ["A) 2name", "B) my-name", "C) user_name", "D) class"],
        "answer": "C",
        "explanation": (
            "Variable names cannot start with a digit, cannot contain hyphens, "
            "and cannot be reserved keywords like 'class'."
        ),
    },
    {
        "prompt": "What data type is the value 3.14 in Python?",
        "options": ["A) int", "B) str", "C) bool", "D) float"],
        "answer": "D",
        "explanation": "Numbers with a decimal point are stored as float values.",
    },
    {
        "prompt": "How do you write a single-line comment in Python?",
        "options": ["A) // comment", "B) <!-- comment -->", "C) # comment", "D) /* comment */"],
        "answer": "C",
        "explanation": "Python uses the hash symbol (#) for single-line comments.",
    },
    {
        "prompt": "What data type does the input() function ALWAYS return?",
        "options": ["A) int", "B) str", "C) float", "D) It depends on what the user types"],
        "answer": "B",
        "explanation": "input() always returns a string (str). Use int() or float() to convert it.",
    },
    {
        "prompt": "What is the output of: print(type(True))?",
        "options": ["A) <class 'str'>", "B) <class 'int'>", "C) <class 'bool'>", "D) <class 'true'>"],
        "answer": "C",
        "explanation": "True and False (capitalized) are Boolean (bool) values in Python.",
    },
    {
        "prompt": "Which expression correctly converts the string '25' into an integer?",
        "options": ["A) str('25')", "B) int('25')", "C) num('25')", "D) integer('25')"],
        "answer": "B",
        "explanation": "int('25') converts the numeric string '25' into the integer 25.",
    },
    {
        "prompt": "What is the result of 10 % 3 in Python?",
        "options": ["A) 3", "B) 3.33", "C) 1", "D) 0"],
        "answer": "C",
        "explanation": "The modulo operator (%) returns the remainder. 10 divided by 3 leaves remainder 1.",
    },
    {
        "prompt": "Which keyword is used to check another condition if the first 'if' is False?",
        "options": ["A) elseif", "B) elif", "C) else if", "D) otherwise"],
        "answer": "B",
        "explanation": "Python uses 'elif' (short for 'else if').",
    },
    {
        "prompt": "Which symbol is used to check if two values are equal in Python?",
        "options": ["A) =", "B) ==", "C) ===", "D) equals"],
        "answer": "B",
        "explanation": "A single '=' assigns a value; double '==' checks equality.",
    },
]

LOGIC_EXERCISES = [
    {
        "prompt": "What is the next number in the sequence: 2, 4, 8, 16, ___ ?",
        "options": ["A) 18", "B) 24", "C) 32", "D) 30"],
        "answer": "C",
        "explanation": "Each number is multiplied by 2: 16 * 2 = 32.",
    },
    {
        "prompt": "A number is EVEN when dividing it by 2 gives what remainder?",
        "options": ["A) 1", "B) 0", "C) 2", "D) 0.5"],
        "answer": "B",
        "explanation": "Even numbers divide cleanly by 2 with remainder 0 (number % 2 == 0).",
    },
    {
        "prompt": "Look at these steps: x = 5; y = 3; x = x + y; y = x - y. What is the final value of y?",
        "options": ["A) 2", "B) 3", "C) 5", "D) 8"],
        "answer": "C",
        "explanation": "First x becomes 5 + 3 = 8. Then y becomes 8 - 3 = 5. (This swaps values!)",
    },
    {
        "prompt": (
            "If you start with total = 0 and add each number from 1 to 4 "
            "one by one, what is total at the end?"
        ),
        "options": ["A) 4", "B) 6", "C) 10", "D) 12"],
        "answer": "C",
        "explanation": "0 + 1 = 1; 1 + 2 = 3; 3 + 3 = 6; 6 + 4 = 10.",
    },
    {
        "prompt": (
            "Rule: If score >= 50, print 'Pass', else print 'Try Again'. "
            "What prints when score is 50?"
        ),
        "options": ["A) Pass", "B) Try Again", "C) Nothing", "D) Error"],
        "answer": "A",
        "explanation": "'>=' means 'greater than or equal to'. Since 50 equals 50, it prints 'Pass'.",
    },
]

DATA_LITERACY_QUESTIONS = [
    {
        "prompt": "What is the average (mean) of the numbers 10, 20, and 30?",
        "options": ["A) 15", "B) 20", "C) 25", "D) 60"],
        "answer": "B",
        "explanation": "Mean = (10 + 20 + 30) / 3 = 60 / 3 = 20.",
    },
    {
        "prompt": "In a spreadsheet or CSV table, what does each ROW usually represent?",
        "options": [
            "A) A single record or observation (e.g., one student)",
            "B) A chart title",
            "C) A programming language",
            "D) A single formula only",
        ],
        "answer": "A",
        "explanation": "Rows represent individual records; columns represent attributes/features.",
    },
    {
        "prompt": "Which chart is BEST for comparing sales across 5 different product categories?",
        "options": ["A) Bar chart", "B) Blank table", "C) Single number", "D) Audio clip"],
        "answer": "A",
        "explanation": "Bar charts make comparing discrete categories easy and clear.",
    },
    {
        "prompt": "A dataset has a blank cell for a customer's age. What is this called?",
        "options": ["A) A loop", "B) A missing value", "C) A syntax error", "D) A Boolean"],
        "answer": "B",
        "explanation": "Empty or unknown entries in data are called missing values and must be handled carefully.",
    },
    {
        "prompt": "Why should data be cleaned before building a chart or AI model?",
        "options": [
            "A) To make the file name longer",
            "B) To remove errors, duplicates, and inconsistencies so results are reliable",
            "C) To delete all numbers from the dataset",
            "D) To avoid using Python",
        ],
        "answer": "B",
        "explanation": "Clean data leads to accurate analysis and trustworthy AI/ML predictions ('garbage in, garbage out').",
    },
]

PRACTICAL_EXERCISES = [
    {
        "title": "Practical Exercise 1: Personal Greeting",
        "task": "Write a Python program that asks for your name and prints: 'Hello, <name>! Welcome to Challenge 32.'",
        "hint": "Use input() to get the name and print() with an f-string.",
    },
    {
        "title": "Practical Exercise 2: Simple Sum Calculator",
        "task": "Ask the user for two whole numbers, convert them with int(), and print their sum.",
        "hint": "num1 = int(input('First number: '))",
    },
    {
        "title": "Practical Exercise 3: Even or Odd Checker",
        "task": "Ask for a number and print whether it is Even or Odd using % and if/else.",
        "hint": "If number % 2 == 0, it is Even; otherwise, it is Odd.",
    },
]


def get_skill_level(score, max_score):
    percentage = (score / max_score) * 100
    if percentage >= 80:
        return "Strong Beginner / Ready for Next Level"
    if percentage >= 50:
        return "Developing Beginner (Good Foundation)"
    return "Absolute Beginner (Great Starting Point!)"


def ask_section(section_title, questions):
    print("\n" + "=" * 68)
    print(f"SECTION: {section_title} ({len(questions)} questions)")
    print("=" * 68)

    score = 0
    review_notes = []

    for index, q in enumerate(questions, start=1):
        print(f"\nQ{index}. {q['prompt']}")
        for option in q["options"]:
            print(f"   {option}")

        while True:
            user_answer = input("Your answer (A/B/C/D): ").strip().upper()
            if user_answer in {"A", "B", "C", "D"}:
                break
            print("Please enter only A, B, C, or D.")

        if user_answer == q["answer"]:
            score += 1
            print("   -> Correct!")
        else:
            print(f"   -> Not quite. Correct answer: {q['answer']}")
            print(f"   -> Why: {q['explanation']}")
            review_notes.append(f"Q{index}: Your answer={user_answer}, Correct={q['answer']} ({q['explanation']})")

    return score, review_notes


def preview_questions():
    sections = [
        ("Python Knowledge", PYTHON_QUESTIONS),
        ("Programming Logic", LOGIC_EXERCISES),
        ("Data Literacy", DATA_LITERACY_QUESTIONS),
    ]
    for title, questions in sections:
        print("\n" + "=" * 68)
        print(f"{title} ({len(questions)} Questions)")
        print("=" * 68)
        for index, q in enumerate(questions, start=1):
            print(f"\nQ{index}. {q['prompt']}")
            for option in q["options"]:
                print(f"   {option}")
    show_practical_exercises()


def show_practical_exercises():
    print("\n" + "=" * 68)
    print("PRACTICAL CODING EXERCISES (Self-Check - Optional 3 points)")
    print("=" * 68)
    for ex in PRACTICAL_EXERCISES:
        print(f"\n{ex['title']}")
        print(f"  Task: {ex['task']}")
        print(f"  Hint: {ex['hint']}")


def record_and_display_results(py_score, logic_score, data_score, learner_name, date_str):
    total_score = py_score + logic_score + data_score
    total_max = len(PYTHON_QUESTIONS) + len(LOGIC_EXERCISES) + len(DATA_LITERACY_QUESTIONS)

    py_level = get_skill_level(py_score, len(PYTHON_QUESTIONS))
    logic_level = get_skill_level(logic_score, len(LOGIC_EXERCISES))
    data_level = get_skill_level(data_score, len(DATA_LITERACY_QUESTIONS))
    overall_level = get_skill_level(total_score, total_max)

    summary = f"""
====================================================================
YOUR ACTUAL BASELINE ASSESSMENT SUMMARY
====================================================================
Name : {learner_name}
Date : {date_str}

1. Python Knowledge  : {py_score} / {len(PYTHON_QUESTIONS)}  ({py_score * 10}%)  -> {py_level}
2. Programming Logic : {logic_score} / {len(LOGIC_EXERCISES)}   ({logic_score * 20}%)  -> {logic_level}
3. Data Literacy     : {data_score} / {len(DATA_LITERACY_QUESTIONS)}   ({data_score * 20}%)  -> {data_level}
--------------------------------------------------------------------
TOTAL QUIZ SCORE     : {total_score} / {total_max} ({(total_score / total_max) * 100:.1f}%)
OVERALL LEVEL        : {overall_level}
====================================================================

Next Step:
  Copy these ACTUAL numbers into baseline_results.md and
  Day5/learning_report.md. Do NOT modify them to look higher—
  honest baselines help track real progress!
"""
    print(summary)

    save_choice = input("Save a local copy to Day1/my_assessment_attempt.txt? (y/n): ").strip().lower()
    if save_choice == "y":
        output_path = "Day1/my_assessment_attempt.txt"
        try:
            with open(output_path, "w", encoding="utf-8") as file:
                file.write(summary)
            print(f"Saved! You can review your results at {output_path}.")
        except OSError:
            with open("my_assessment_attempt.txt", "w", encoding="utf-8") as file:
                file.write(summary)
            print("Saved! You can review your results at my_assessment_attempt.txt.")


def run_interactive_assessment():
    print("\nWelcome! Let's record your honest Week 1 Day 1 baseline.")
    learner_name = input("Enter your name (or press Enter for 'Learner'): ").strip() or "Learner"
    date_str = input("Enter today's date (e.g., YYYY-MM-DD): ").strip() or "Not Entered"

    py_score, py_notes = ask_section("Python Knowledge", PYTHON_QUESTIONS)
    logic_score, logic_notes = ask_section("Programming Logic", LOGIC_EXERCISES)
    data_score, data_notes = ask_section("Data Literacy", DATA_LITERACY_QUESTIONS)

    record_and_display_results(py_score, logic_score, data_score, learner_name, date_str)

    all_notes = py_notes + logic_notes + data_notes
    if all_notes:
        print("\nTopics to review during Week 1:")
        for note in all_notes:
            print(f"  - {note}")
    else:
        print("\nGreat job! You answered every quiz question correctly.")

    show_practical_exercises()
    print("\nTake a screenshot of your final score summary and save it in proofs/!")


def main():
    print("=" * 68)
    print("Challenge 32: Google Cloud AI Hackathon - Week 1, Day 1")
    print("Beginner Baseline Assessment")
    print("=" * 68)
    print("1. Take the full interactive assessment (20 questions + scoring)")
    print("2. Preview all questions without scoring")
    print("3. View practical coding exercises only")
    print("4. Exit")

    choice = input("\nChoose an option (1-4): ").strip()

    if choice == "1":
        run_interactive_assessment()
    elif choice == "2":
        preview_questions()
    elif choice == "3":
        show_practical_exercises()
    elif choice == "4":
        print("Exiting. Come back whenever you're ready to take your baseline!")
    else:
        print("Invalid choice. Please run the script again and enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
