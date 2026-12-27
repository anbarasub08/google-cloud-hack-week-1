# Challenge 32: Google Cloud AI Hackathon — Week 1 Project

A beginner-friendly Python learning repository prepared for **Challenge 32: Google Cloud AI Hackathon** (organized by **Evonence**), covering **Week 1 (Days 1–5)**.

> **Mandatory Week 1 Task:** Create a GitHub repository (`Challenge32_Week1`) and record actual baseline results.  
> **Expected Evidence:** Learning report (`Day5/learning_report.md`) with supporting real screenshots inside `proofs/`.

---

## Project Overview

This repository provides a complete, step-by-step Week 1 workspace designed for beginners:
- Honest baseline assessment in Python, programming logic, and data literacy
- Windows 11 environment setup guide and automated verification script
- Well-commented Python fundamentals scripts and Jupyter notebooks
- Logic exercises covering conditionals, loops, and classic beginner problems
- GitHub setup guide, daily learning log, baseline report, and submission-ready report template

---

## Objectives

1. Measure your real starting skill level (no guessed or fake scores).
2. Set up and verify Python, VS Code, Jupyter Notebook, and Git on Windows 11.
3. Learn and practice Python variables, data types, input/output, type conversion, and arithmetic operators.
4. Build problem-solving logic using `if/elif/else`, `for` loops, and `while` loops.
5. Publish the complete Week 1 workspace to GitHub and submit the learning report with proofs.

---

## Technologies Used

- **Python 3** (standard library for all Day 1–4 `.py` scripts)
- **VS Code** (with Python & Jupyter extensions)
- **Jupyter Notebook** (`.ipynb` interactive practice notebooks)
- **Git & Git Bash** (version control on Windows 11)
- **GitHub** (remote repository hosting & submission)

---

## Folder Structure

```text
Challenge32_Week1/
├── README.md                         # Project overview & instructions
├── baseline_results.md               # Actual Day 1 baseline score sheet (fill in after quiz)
├── learning_log.md                   # Day 1–5 daily learning journal
├── requirements.txt                  # Jupyter packages list
├── .gitignore                        # Ignores cache, .venv, secrets, temp notes
│
├── Day1/
│   ├── baseline_assessment.py        # Interactive 20-question quiz + 3 practical tasks
│   └── baseline_assessment.ipynb     # Notebook version with TODO cells & score calculator
│
├── Day2/
│   ├── environment_setup.md          # Complete Windows 11 setup guide
│   └── environment_check.py          # Checks Python, packages, Jupyter, Git & VS Code
│
├── Day3/
│   ├── variables_datatypes.py        # Variables, str/int/float/bool, casting, operators
│   ├── input_output.py               # Interactive input(), print(), f-strings, math
│   └── python_basics.ipynb           # Hands-on Day 3 notebook
│
├── Day4/
│   ├── conditional_exercises.py      # if, if-else, if-elif-else, number checks, largest of 3
│   ├── loop_exercises.py             # for/while loops, tables, sum, star pattern, FizzBuzz
│   └── logic_practice.ipynb          # Hands-on Day 4 notebook
│
├── Day5/
│   ├── github_setup.md               # Step-by-step Git Bash & GitHub publishing guide
│   └── learning_report.md            # Submission report template (update before submitting)
│
└── proofs/
    └── screenshots_instructions.md   # Real screenshot checklist & naming guide
```

---

## Installation Instructions (Windows 11)

Full instructions with troubleshooting are in [`Day2/environment_setup.md`](Day2/environment_setup.md).

Quick start:
```powershell
# 1. Verify Python and Git are installed
python --version
git --version

# 2. (Optional, recommended) Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# 3. Install Jupyter Notebook dependencies
pip install -r requirements.txt

# 4. Run the environment verification script
python Day2/environment_check.py
```

*(If `python` is not recognized on Windows 11, try `py` instead and check App Execution Aliases in Windows Settings.)*

---

## Execution Instructions

Run each script from inside the `Challenge32_Week1` folder:

```powershell
# Day 1 — Baseline Assessment
python Day1/baseline_assessment.py

# Day 2 — Environment Verification
python Day2/environment_check.py

# Day 3 — Python Fundamentals
python Day3/variables_datatypes.py
python Day3/input_output.py

# Day 4 — Logic Exercises
python Day4/conditional_exercises.py
python Day4/loop_exercises.py
```

To run the `.ipynb` notebooks (`Day1`, `Day3`, `Day4`):
- Open them directly in **VS Code** and click **Select Kernel**, **OR**
- Start Jupyter from the terminal with:
  ```powershell
  jupyter notebook
  ```

---

## Day-Wise Progress

Update the Status column as you actually complete each day:

| Day | Topic | Files | Learner Status |
|---|---|---|---|
| Day 1 | Baseline Assessment | `Day1/baseline_assessment.py`, `.ipynb` | `[ ] Pending Learner Completion` |
| Day 2 | Environment Setup | `Day2/environment_setup.md`, `environment_check.py` | `[ ] Pending Learner Completion` |
| Day 3 | Python Fundamentals | `Day3/variables_datatypes.py`, `input_output.py`, `.ipynb` | `[ ] Pending Learner Completion` |
| Day 4 | Logic Exercises | `Day4/conditional_exercises.py`, `loop_exercises.py`, `.ipynb` | `[ ] Pending Learner Completion` |
| Day 5 | GitHub & Learning Report | `Day5/github_setup.md`, `learning_report.md` | `[ ] Pending Learner Completion` |

---

## Baseline Assessment

Your honest starting scores should be recorded in [`baseline_results.md`](baseline_results.md) after completing `Day1/baseline_assessment.py` (or the notebook):
- **Python Knowledge:** `[Not Recorded Yet]` / 10
- **Programming Logic:** `[Not Recorded Yet]` / 5
- **Data Literacy:** `[Not Recorded Yet]` / 5
- **Total Quiz Score:** `[Not Recorded Yet]` / 20

---

## GitHub Repository Details

Follow [`Day5/github_setup.md`](Day5/github_setup.md) to create and push your own repository, then replace these placeholders:
- **Repository Name:** `Challenge32_Week1`
- **Repository URL:** `[Not Pushed Yet — Paste https://github.com/<your-username>/Challenge32_Week1]`
- **Branch:** `main`
- **Push Status:** `[Not Pushed Yet]`

---

## Evidence Section

Real screenshots confirming your progress belong inside the [`proofs/`](proofs/) folder. Follow [`proofs/screenshots_instructions.md`](proofs/screenshots_instructions.md) for exactly what to capture and how to name each file.

- Final Report: [`Day5/learning_report.md`](Day5/learning_report.md)
- Daily Log: [`learning_log.md`](learning_log.md)
- Baseline Results: [`baseline_results.md`](baseline_results.md)
