import importlib.metadata
import platform
import shutil
import subprocess
import sys


def run_command_version(command):
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        output = (completed.stdout or completed.stderr).strip()
        first_line = output.splitlines()[0] if output else "No output"
        return completed.returncode == 0, first_line
    except (FileNotFoundError, OSError, subprocess.TimeoutExpired) as exc:
        return False, str(exc)


def check_python():
    print("\n1. PYTHON CHECK")
    print("-" * 55)
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    print(f"   OS              : {platform.system()} {platform.release()}")
    print(f"   Python Version  : {version_str}")
    print(f"   Executable Path : {sys.executable}")

    if version >= (3, 9):
        print("   Status          : [OK] Python version is supported (3.9+).")
        return True
    print("   Status          : [WARNING] Python 3.9+ is recommended.")
    return False


def check_package(package_name, required=True):
    try:
        version = importlib.metadata.version(package_name)
        print(f"   [OK]       {package_name:<12} -> version {version}")
        return True
    except importlib.metadata.PackageNotFoundError:
        tag = "[MISSING] " if required else "[OPTIONAL]"
        note = "Install with: pip install -r requirements.txt" if required else "Useful in Week 2+"
        print(f"   {tag} {package_name:<12} -> not installed ({note})")
        return False


def check_packages():
    print("\n2. PYTHON PACKAGES CHECK")
    print("-" * 55)
    required_packages = ["jupyter", "notebook", "ipykernel"]
    optional_packages = ["pandas", "numpy", "matplotlib"]

    all_required_ok = True
    print("   Required for Week 1 notebooks:")
    for pkg in required_packages:
        if not check_package(pkg, required=True):
            all_required_ok = False

    print("\n   Optional (helpful starting in Week 2):")
    for pkg in optional_packages:
        check_package(pkg, required=False)

    return all_required_ok


def check_jupyter():
    print("\n3. JUPYTER AVAILABILITY CHECK")
    print("-" * 55)
    cli_path = shutil.which("jupyter")
    if cli_path:
        ok, output = run_command_version([cli_path, "--version"])
        status = "[OK]" if ok else "[WARNING]"
        print(f"   {status} 'jupyter' command found at: {cli_path}")
        print(f"        Version info: {output}")
        return ok

    ok, output = run_command_version([sys.executable, "-m", "jupyter", "--version"])
    if ok:
        print("   [OK] Jupyter is available via `python -m jupyter`")
        print(f"        Version info: {output}")
        return True

    print("   [MISSING] Jupyter is not available yet.")
    print("             Fix: pip install jupyter notebook ipykernel")
    return False


def check_git():
    print("\n4. GIT AVAILABILITY CHECK")
    print("-" * 55)
    git_path = shutil.which("git")
    if git_path:
        ok, output = run_command_version([git_path, "--version"])
        if ok:
            print(f"   [OK] Git found: {output}")
            print(f"        Path: {git_path}")
            return True

    print("   [MISSING] Git was not found on PATH.")
    print("             Fix: Install Git from https://git-scm.com/download/win")
    return False


def check_vscode():
    print("\n5. VS CODE CHECK (Bonus)")
    print("-" * 55)
    code_path = shutil.which("code")
    if code_path:
        ok, output = run_command_version([code_path, "--version"])
        if ok:
            print(f"   [OK] VS Code CLI found: {output}")
            return True
    print("   [INFO] 'code' CLI not found on PATH (VS Code may still be installed).")
    return False


def main():
    print("=" * 55)
    print("Challenge 32 - Week 1, Day 2: Environment Check")
    print("=" * 55)

    python_ok = check_python()
    packages_ok = check_packages()
    jupyter_ok = check_jupyter()
    git_ok = check_git()
    check_vscode()

    print("\n" + "=" * 55)
    print("FINAL SUMMARY")
    print("=" * 55)
    if python_ok and packages_ok and jupyter_ok and git_ok:
        print("SUCCESS: All required Week 1 tools are installed and ready!")
    else:
        print("ACTION NEEDED: One or more required items are missing.")
        print("Follow the [MISSING] fix instructions above or see:")
        print("  Day2/environment_setup.md")
    print("=" * 55)


if __name__ == "__main__":
    main()
