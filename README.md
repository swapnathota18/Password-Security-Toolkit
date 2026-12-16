# Password Security Toolkit

A Python-based desktop application built using Tkinter to analyze password strength, generate secure passwords, calculate password entropy, and check passwords against known data breaches.


## Application Preview

![Password Security Toolkit](password-toolkit-preview.png)

## Features
- **Password Strength Analyzer** – Evaluates passwords using five security criteria.
- **Strength Meter** – Displays a visual password strength score.
- **Entropy Calculator** – Estimates password entropy in bits.
- **Secure Password Generator** – Generates random passwords using selected character types.
- **Copy Password** – Copies generated passwords to the clipboard.
- **Data Breach Checker** – Checks passwords using the Have I Been Pwned Pwned Passwords API.

## Technologies Used

- Python
- Tkinter
- Requests
- Hashlib
- Secrets
- Regular expressions and string utilities

## Project Structure

```text
Password-security-toolkit/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── modules/
    ├── __init__.py
    ├── breach_checker.py
    ├── entropy_calculator.py
    ├── password_generator.py
    └── strength_checker.py
```

## Installation

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Open the project folder:

   ```bash
   cd Password-security-toolkit
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Application

```bash
python app.py
```

## Security Information

The breach checker uses the Have I Been Pwned Pwned Passwords API with its k-anonymity method. The password is hashed locally using SHA-1, and only the first five characters of the hash are sent to the API.

**Important:** This is an educational project. Do not use it as the sole security measure for real accounts.

## Author

Developed as a Python cybersecurity project.
