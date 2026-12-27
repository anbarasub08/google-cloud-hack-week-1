# Day 2 — Windows 11 Environment Setup Guide

This guide walks you step by step through installing and verifying every tool needed for **Challenge 32: Google Cloud AI Hackathon (Week 1)** on **Windows 11**:
1. **Python**
2. **VS Code**
3. **Jupyter Notebook**
4. **Git (and Git Bash)**

---

## 1. Install Python on Windows 11

1. Download the latest stable Python 3 installer (Python 3.10 or newer recommended) from:
   https://www.python.org/downloads/windows/
2. Run the downloaded `.exe` installer.
3. **VERY IMPORTANT:** On the first screen, check BOTH boxes:
   - `[x]` **Use admin privileges when installing py.exe** (if available)
   - `[x]` **Add python.exe to PATH**
4. Click **Install Now** and wait for **Setup was successful**.
5. Close and reopen your terminal (**Windows Terminal** / **PowerShell**).

### Verify Python
```powershell
python --version
py --version
pip --version
```
Expected example output:
```text
Python 3.12.x
Python 3.12.x
pip 24.x.x ...
```

> **Windows 11 Tip:** If `python --version` opens the Microsoft Store or says it cannot be accessed:
> 1. Open **Settings → Apps → Advanced app settings → App execution aliases**.
> 2. Turn **OFF** `python.exe` and `python3.exe` (App Installer).
> 3. Reopen your terminal and test `python --version` again (or use `py --version`).

---

## 2. Install Visual Studio Code (VS Code)

1. Download the Windows installer from:
   https://code.visualstudio.com/download
2. Run the installer and accept the default options.
   - Make sure **Add to PATH** and **Open with Code** options are checked.
3. Open **VS Code**.
4. Open the **Extensions** panel (`Ctrl + Shift + X`) and install:
   - **Python** (by Microsoft)
   - **Jupyter** (by Microsoft)
5. Open your project folder in VS Code:
   - **File → Open Folder… →** select `Challenge32_Week1`

### Verify VS Code from Terminal
```powershell
code --version
```

---

## 3. Install Jupyter Notebook

Open a terminal inside the `Challenge32_Week1` folder (in VS Code: **Terminal → New Terminal**).

### Option A: Quick Install (Global / User)
```powershell
pip install -r requirements.txt
```

### Option B: Recommended Virtual Environment Setup
Creating a virtual environment (`.venv`) keeps this project's packages neatly isolated:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
> If PowerShell blocks script execution, run once:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

### Verify Jupyter Notebook
```powershell
jupyter --version
```
Or, if `jupyter` is not in PATH yet:
```powershell
python -m jupyter --version
```

### Launch Jupyter Notebook
```powershell
jupyter notebook
```
Your default browser will open a tab showing the `Challenge32_Week1` files. Click any `.ipynb` file (like `Day1/baseline_assessment.ipynb`) to open it.

---

## 4. Install Git & Git Bash on Windows 11

1. Download **Git for Windows** from:
   https://git-scm.com/download/win
2. Run the installer and keep the recommended defaults (this installs both `git` and **Git Bash**).
3. Close and reopen your terminal.

### Verify Git
```powershell
git --version
```
Expected example output:
```text
git version 2.xx.x.windows.1
```

### Configure Your Git Identity (Run Once in Git Bash or PowerShell)
Replace with your own name and the email linked to your GitHub account:
```bash
git config --global user.name "Your Full Name"
git config --global user.email "you@example.com"
git config --list
```

---

## 5. Run the Environment Verification Script

Run the built-in checker script from inside `Challenge32_Week1`:
```powershell
python Day2/environment_check.py
```
(If `python` isn't linked yet, try `py Day2/environment_check.py`.)

Review every `[OK]`, `[MISSING]`, and `[OPTIONAL]` line. Fix any `[MISSING]` item before moving to Day 3.

---

## 6. Common Troubleshooting

| Problem | Quick Fix |
|---|---|
| `'python' is not recognized` | Re-run the Python installer, click **Modify**, and enable **Add Python to PATH**. Also check Windows App Execution Aliases. |
| `'pip' is not recognized` | Use `python -m pip install -r requirements.txt` instead of `pip`. |
| `'jupyter' is not recognized` | Run `python -m pip install jupyter notebook ipykernel`, then launch with `python -m notebook`. |
| `'git' is not recognized` | Restart VS Code / Terminal after installing Git. Check that `C:\Program Files\Git\cmd` is in your system PATH. |
| VS Code asks to select a Python kernel | Click **Select Kernel** (top right of `.ipynb`) and pick your Python 3 / `.venv` environment. |

---

## 7. Manual Steps & Proof to Capture (Day 2)
1. Install or verify Python, VS Code, Jupyter Notebook, and Git on Windows 11.
2. Run `python Day2/environment_check.py` in your terminal.
3. Capture screenshots showing:
   - `python --version`, `git --version`, and `jupyter --version` output
   - `python Day2/environment_check.py` full output
   - VS Code open with the `Challenge32_Week1` folder and Python/Jupyter extensions installed
4. Save them inside the `proofs/` folder (see `proofs/screenshots_instructions.md`).
