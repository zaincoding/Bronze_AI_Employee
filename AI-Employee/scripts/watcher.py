import os
import time
import shutil

INBOX = "../vault/AI_Employee_Vault/Inbox"
NEEDS_ACTION = "../vault/AI_Employee_Vault/Needs_Action"

print("AI Employee Watcher started...")

seen = set(os.listdir(INBOX))

while True:
    current = set(os.listdir(INBOX))
    new_files = current - seen

    for file in new_files:
        src = os.path.join(INBOX, file)
        dst = os.path.join(NEEDS_ACTION, file)

        shutil.move(src, dst)
        print(f"Task moved to Needs_Action: {file}")

    seen = current
    time.sleep(30)