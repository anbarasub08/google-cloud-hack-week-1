# Day 5 — GitHub Repository Setup & Submission Guide

This guide shows you step by step how to publish your **`Challenge32_Week1`** project to GitHub using **Git Bash** on Windows 11.

> **Important Rule:** Only push to a **new repository you own** named `Challenge32_Week1`. Never force-push or push to an existing repository without permission.

---

## Step 1: Create a GitHub Account (If You Don't Have One)

1. Go to https://github.com/
2. Click **Sign up**.
3. Enter your email address, create a strong password, and choose a clean username (for example, `yourname-dev`).
4. Verify your email address.
5. Sign in to your new GitHub account.

---

## Step 2: Create a New Repository Named `Challenge32_Week1`

1. In the top-right corner of GitHub, click the **`+`** icon → **New repository**.
2. Fill in the form:
   - **Repository name:** `Challenge32_Week1`
   - **Description:** `Challenge 32: Google Cloud AI Hackathon (Evonence) - Week 1 Python Fundamentals & Baseline Results`
   - **Visibility:** Choose **Public** (recommended so hackathon mentors/judges can view it) or Private if instructed otherwise.
   - **DO NOT** check "Add a README file", "Add .gitignore", or "Choose a license" (you already created these locally!).
3. Click **Create repository**.
4. Copy the HTTPS URL shown on the next page. It will look like:
   ```text
   https://github.com/<your-username>/Challenge32_Week1.git
   ```

---

## Step 3: Open Git Bash Inside `Challenge32_Week1`

1. Open **File Explorer** and navigate into your `Challenge32_Week1` folder.
2. Right-click inside the folder → **Open Git Bash here** (on Windows 11, click **Show more options** if needed).
3. Confirm you are inside the right folder:
   ```bash
   pwd
   ls -la
   ```
   You should see `README.md`, `baseline_results.md`, `learning_log.md`, `requirements.txt`, `.gitignore`, `Day1/`–`Day5/`, and `proofs/`.

---

## Step 4: Configure Git (One-Time Setup)

Replace the placeholders with your actual name and GitHub email:
```bash
git config --global user.name "Your Full Name"
git config --global user.email "your-email@example.com"
git config --list
```

---

## Step 5: Initialize Git, Stage Files & Make Your First Commit

> **Wait before committing:** First update `baseline_results.md`, `learning_log.md`, `Day5/learning_report.md`, and add your real screenshots inside `proofs/` so your repository contains your genuine completed work!

Run these exact commands one by one in **Git Bash**:

```bash
# 1. Initialize a new local Git repository
git init

# 2. Check the current status of your files
git status

# 3. Rename the default branch to 'main'
git branch -M main

# 4. Stage all project files (respects .gitignore automatically!)
git add .

# 5. Double-check what will be committed (make sure no secrets or temp files are listed)
git status

# 6. Create your first commit with a clear message
git commit -m "Complete Week 1 Python learning project and baseline results"
```

---

## Step 6: Connect to GitHub & Push

Replace `<your-username>` with your actual GitHub username:

```bash
# 1. Connect your local repository to your GitHub repository
git remote add origin https://github.com/<your-username>/Challenge32_Week1.git

# 2. Verify the remote URL
git remote -v

# 3. Push your code to the 'main' branch on GitHub
git push -u origin main
```

When prompted to authenticate on Windows:
- **Git Credential Manager** will usually open a browser window → click **Sign in with your browser** and authorize GitHub.
- If asked for a password in the terminal, **do not use your GitHub account password**—use a **Personal Access Token (classic)** created under **GitHub → Settings → Developer settings → Personal access tokens**.

---

## Step 7: Verify on GitHub

1. Refresh your browser page: `https://github.com/<your-username>/Challenge32_Week1`
2. Confirm that all folders (`Day1/`–`Day5/`, `proofs/`) and root files (`README.md`, `baseline_results.md`, `learning_log.md`, `requirements.txt`) appear cleanly.
3. Verify `README.md` renders nicely on the main page.
4. Copy your exact live repository URL and paste it into `README.md` and `Day5/learning_report.md`, then commit & push that final update:
   ```bash
   git add README.md Day5/learning_report.md
   git commit -m "Add live GitHub repository link"
   git push
   ```

---

## Common Git Troubleshooting

| Error / Message | Quick Fix |
|---|---|
| `remote origin already exists` | Check it with `git remote -v`. Only update it if it points to the wrong repo you own: `git remote set-url origin https://github.com/<your-username>/Challenge32_Week1.git` |
| `rejected (fetch first)` | Your GitHub repo already has a README/commit. Confirm it's your own new repo, then run `git pull origin main --allow-unrelated-histories` and push again. |
| `Authentication failed` | Use Git Credential Manager browser login or a Personal Access Token (PAT) with `repo` scope. |
| Accidental file staged | Unstage with `git reset <file-path>` before committing. |

---

## Manual Steps & Proof to Capture (Day 5)
1. Complete your real Week 1 exercises, baseline assessment, and markdown reports.
2. Run the Git Bash commands above to push to your own `Challenge32_Week1` GitHub repository.
3. Capture screenshots showing:
   - Git Bash output of `git status`, `git commit`, and `git push -u origin main`
   - Your GitHub repository page in the browser showing all folders, `README.md`, and commits
4. Save these screenshots inside `proofs/` (see `proofs/screenshots_instructions.md`).
