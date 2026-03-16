import os
import time
import subprocess

# Get current script location
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Go to project root (one level up from scripts)
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

# Vault path
VAULT_PATH = os.path.join(PROJECT_ROOT, "vault", "AI_Employee_Vault")
NEEDS_ACTION = os.path.join(VAULT_PATH, "Needs_Action")

print("AI Orchestrator started...")

while True:
    files = os.listdir(NEEDS_ACTION)

    if files:
        print("Tasks detected. Calling AI...")

        prompt = (
            "You are a Digital AI Employee."
            "Read files in Needs_Action and process them"
            "using Skills/process_task.md then move them to Done."
        )

        subprocess.run(
    [r"C:\Users\Hp\AppData\Roaming\npm\qwen.cmd", prompt, "-y"],
    cwd=PROJECT_ROOT,
    check=True
)

    else:
        print("No tasks found.")

    time.sleep(10)