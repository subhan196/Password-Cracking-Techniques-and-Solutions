# Password Cracking Techniques and Solutions
**Information Security Project (Python)**

## Overview
This project demonstrates two common password-related attacks and implements
working solutions for each, entirely in Python.

| Attack | Solution(s) Implemented |
|---|---|
| **1. Brute Force Attack** | (a) Strong Password Policy (8+ chars, capital letter, number, special sign) <br> (b) Account lockout after 5 wrong password attempts |
| **2. Phishing Attack** | 2-Factor Authentication (OTP) |

## How to Run
python3 main.py

You'll get an interactive menu:
1. **Register a new user** — enforces the strong password policy.
2. **Login** — 5 wrong attempts locks the account; a correct password
   then requires a One-Time Passcode (OTP) to fully log in.
3. **Brute Force Attack demonstration** — shows how quickly a short/weak
   password can be cracked, and calculates how long a strong password
   would take (to prove the policy works).
4. **Phishing Attack awareness quiz** — sample legitimate vs. phishing
   messages, teaching you to spot red flags.
5. **Admin: unlock account** — simulates an administrator resetting a
   locked-out account.

## Project Structure
password_security_project/
├── main.py                        # Interactive menu tying everything together
├── modules/
│   ├── password_policy.py         # Strong password rule enforcement
│   ├── login_system.py            # Registration + login + 5-attempt lockout
│   ├── brute_force.py             # Brute force attack demo & time estimation
│   ├── phishing_awareness.py      # Phishing red-flag awareness quiz
│   └── otp_2fa.py                 # OTP generation + verification (2FA)
└── README.md

## Notes on Design Choices
- Passwords are hashed with SHA-256 before storage — an attacker who
  steals the "database" only gets hashes, not plaintext passwords.
- The brute force demo only attacks a password typed in during that
  session, capped at 4 characters so it finishes quickly. For strong
  passwords, the program calculates the estimated cracking time instead
  of actually running the attack.
- The phishing module teaches recognition of red flags rather than
  simulating a real fake login page.
- The OTP module simulates sending a one-time code (printed to console)
  that expires after 60 seconds and can only be used once.

## Possible Extensions
- Persist users to a database instead of in-memory dictionaries.
- Send real OTPs via an SMS/email API (e.g., Twilio, SMTP).
- Add password expiry and password-reuse checks.
- Log failed login attempts with timestamps for an audit trail.