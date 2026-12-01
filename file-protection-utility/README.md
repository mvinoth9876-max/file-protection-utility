# File Protection Utility

A Python desktop application to convert file contents into a protected format and restore them using the correct password.

## Features
- Graphical file selection
- AES-256-GCM authenticated encryption
- Password-based key derivation using PBKDF2-HMAC-SHA256 (600,000 iterations)
- Random salt and nonce for each encryption
- Restore protected files with the correct password
- Original files are not deleted

## Requirements
- Python 3.10+
- Windows, macOS, or Linux

## Run on Windows (PowerShell)
```powershell
cd file-protection-utility
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## Usage
1. Click **Choose File**.
2. Enter a password of at least 8 characters.
3. Click **Encrypt File**. The encrypted copy ends in `.protected`.
4. To restore, select that `.protected` file and enter the same password.
5. Click **Decrypt / Restore**. A restored copy ending in `.restored` is created.

Keep your password safe. There is no password recovery; a lost password means the file cannot be restored. Keep backups of important files. This is an educational project and has not been independently security-audited.

## Project structure
```text
file-protection-utility/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Upload to GitHub
Create an empty repository, then run:
```powershell
git init
git add .
git commit -m "Add File Protection Utility"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/file-protection-utility.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username.
