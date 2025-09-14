#!/usr/bin/env python3
import os
import subprocess
import sys

# Change this to your venv name (from ex00)
EXPECTED_ENV = "moon"

def check_env():
    venv_path = os.environ.get("VIRTUAL_ENV")
    if not venv_path:
        raise EnvironmentError("Not inside any virtual environment.")
    env_name = os.path.basename(venv_path)
    if env_name != EXPECTED_ENV:
        raise EnvironmentError(f"Wrong environment: {env_name}. Expected: {EXPECTED_ENV}")
    return venv_path

def install_requirements():
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def save_and_display_packages():
    # Freeze installed packages
    result = subprocess.check_output([sys.executable, "-m", "pip", "freeze"])
    packages = result.decode().strip()
    print(packages)

    # Save to requirements.txt
    with open("requirements.txt", "w") as f:
        f.write(packages + "\n")

if __name__ == "__main__":
    check_env()
    install_requirements()
    save_and_display_packages()
