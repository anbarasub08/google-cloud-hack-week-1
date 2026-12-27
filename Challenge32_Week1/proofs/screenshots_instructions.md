# Supporting Proof & Screenshot Instructions

> **Important Rule:** Only save **real screenshots taken from your own computer and GitHub account**. Never create, edit, or fake screenshots or test scores.

---

## How to Take Screenshots on Windows 11

- **Quick Region Capture:** Press `Win + Shift + S`, drag around the terminal/VS Code/browser area, click the notification preview, and save as `.png`.
- **Save Location:** Put every screenshot directly inside this `proofs/` folder using the exact filenames listed below.

---

## Required Screenshot Checklist (Days 1–5)

| Day | Exact Filename to Save | What Must Be Clearly Visible | Status |
|---|---|---|---|
| **Day 1** | `proofs/day1_baseline_score.png` | Final score summary after YOU complete `python Day1/baseline_assessment.py` (or the score calculator cell in `baseline_assessment.ipynb`) | `[ ] Not Captured Yet` |
| **Day 2** | `proofs/day2_environment_check.png` | Full terminal output of `python Day2/environment_check.py` showing Python, packages, Jupyter, and Git status | `[ ] Not Captured Yet` |
| **Day 2** | `proofs/day2_vscode_setup.png` | VS Code open with `Challenge32_Week1` folder and Python/Jupyter extensions visible (optional bonus) | `[ ] Not Captured Yet` |
| **Day 3** | `proofs/day3_python_basics.png` | Terminal output from running `Day3/variables_datatypes.py` and/or `Day3/input_output.py` (or executed cells in `Day3/python_basics.ipynb`) | `[ ] Not Captured Yet` |
| **Day 4** | `proofs/day4_logic_exercises.png` | Terminal output from running `Day4/conditional_exercises.py` and `Day4/loop_exercises.py` (or executed cells in `Day4/logic_practice.ipynb`) | `[ ] Not Captured Yet` |
| **Day 5** | `proofs/day5_git_push.png` | Git Bash window showing `git commit` and successful `git push -u origin main` | `[ ] Not Captured Yet` |
| **Day 5** | `proofs/day5_github_repo.png` | Browser showing your live `https://github.com/<your-username>/Challenge32_Week1` repository with all folders and rendered `README.md` | `[ ] Not Captured Yet` |

---

## Privacy & Safety Checklist Before Uploading Screenshots

Before committing screenshots to a public GitHub repository, double-check that NONE of them show:
- Passwords or GitHub Personal Access Tokens (PAT)
- API keys or cloud billing credentials
- Private email addresses or personal phone numbers (blur them if visible)
- Unrelated private browser tabs or files

---

## Adding Proof Links to Your Final Report

Once a screenshot is saved in `proofs/`, you can embed it in `Day5/learning_report.md` using standard Markdown syntax:

```markdown
![Day 1 Baseline Score](../proofs/day1_baseline_score.png)
```

*(Because `learning_report.md` is inside `Day5/`, use `../proofs/...` to link to images in `proofs/`.)*
