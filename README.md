# 📧 Email Extractor Automation

A simple Python automation project that extracts email addresses from a text file using Regular Expressions (Regex). The program also creates a backup of the original file before processing and saves all unique email addresses into a separate output file.

---

# 🚀 Features

* Extracts valid email addresses from a text file
* Removes duplicate emails automatically
* Saves extracted emails into an output file
* Creates backup of original input file
* Uses Regular Expressions (Regex)
* Beginner-friendly automation project

---

# 🛠 Technologies Used

* Python
* Regular Expressions (`re`)
* File Handling
* OS Module
* Shutil Module

---

# 📂 Project Structure

```text
Email-Extractor-Automation/
│
├── extract_emails.py
├── input.txt
├── extracted_emails.txt
├── README.md
├── requirements.txt
│
├── backup/
│   └── input.txt
│
└── screenshots/
    ├── input_file.png
    ├── terminal_execution.png
    ├── extracted_output.png
    └── backup_created.png
```

---

# ▶️ How to Run

## Step 1: Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Email-Extractor-Automation.git
```

## Step 2: Open Project Folder

```bash
cd Email-Extractor-Automation
```

## Step 3: Run the Program

```bash
python extract_emails.py
```

---

# 📥 Sample Input

Example content inside `input.txt`:

```
Contact us:
support@gmail.com
hello@yahoo.com
admin@company.org
```

---

# 📤 Sample Output

Content inside `extracted_emails.txt`:

```
admin@company.org
hello@yahoo.com
support@gmail.com
```

---

# 📸 Screenshots

## Input File

![Input File](screenshots/input_file.png)

## Terminal Execution

![Terminal Execution](screenshots/terminal_execution.png)

## Extracted Emails Output

![Extracted Output](screenshots/extracted_output.png)

## Backup Folder Created

![Backup Folder](screenshots/backup_created.png)

---

# 📌 Future Improvements

* Add GUI using Tkinter
* Export emails to CSV/Excel
* Scan multiple files automatically
* Add email validation filtering
* Create drag-and-drop interface

---

# 👨‍💻 Author

Bhanu Prakash Chintha

LinkedIn: https://linkedin.com/in/bhanuprakash-chintha
GitHub: https://github.com/bhanuprakash2508
