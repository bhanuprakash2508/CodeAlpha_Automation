import os
import re
import shutil

INPUT_FILE = "input.txt"
OUTPUT_FILE = "extracted_emails.txt"
BACKUP_FOLDER = "backup"

def create_backup():
    if not os.path.exists(BACKUP_FOLDER):
        os.makedirs(BACKUP_FOLDER)

    shutil.copy(INPUT_FILE, os.path.join(BACKUP_FOLDER, INPUT_FILE))

def extract_emails():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: {INPUT_FILE} missing.")
        return

    create_backup()

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = sorted(list(set(re.findall(pattern, content))))

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")

    print(f"Found {len(emails)} unique emails. Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    extract_emails()