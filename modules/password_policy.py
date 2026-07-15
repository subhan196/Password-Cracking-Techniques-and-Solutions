import re

SPECIAL_CHARACTERS = r"!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~"

def check_password_strength(password: str):
    problems = []

    if len(password) < 8:
        problems.append("Password must be at least 8 characters long.")
    if not re.search(r"[A-Z]", password):
        problems.append("Password must contain at least one capital letter (A-Z).")
    if not re.search(r"[0-9]", password):
        problems.append("Password must contain at least one number (0-9).")
    if not re.search(f"[{re.escape(SPECIAL_CHARACTERS)}]", password):
        problems.append("Password must contain at least one special sign (e.g. ! @ # $ %).")

    is_strong = len(problems) == 0
    return is_strong, problems