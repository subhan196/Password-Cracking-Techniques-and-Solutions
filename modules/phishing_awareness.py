SAMPLE_MESSAGES = [
    {
        "from": "security@yourbank-support-alerts.com",
        "subject": "URGENT: Your account will be suspended in 24 hours!",
        "body": "Click the link below immediately and enter your username and password: http://yourbank.verify-account-login.net",
        "is_phishing": True,
        "red_flags": [
            "Creates urgency/fear.",
            "Sender domain doesn't match the real bank's domain.",
            "Link domain also doesn't match the real bank's website.",
            "Asks for a password via an email link.",
        ],
    },
    {
        "from": "no-reply@github.com",
        "subject": "A new SSH key was added to your account",
        "body": "If this was you, no action is needed. If not, review your security settings at github.com/settings/security.",
        "is_phishing": False,
        "red_flags": [],
    },
    {
        "from": "it-support@company-helpdesk-verify.com",
        "subject": "Password Expiry Notice",
        "body": "Your password expires today. Log in now at http://company-portal-login.info and confirm your password and employee ID.",
        "is_phishing": True,
        "red_flags": [
            "Unusual/unofficial sender domain.",
            "Creates urgency.",
            "Link goes to an unfamiliar external domain.",
            "Asks for password + employee ID together.",
        ],
    },
]

def run_quiz():
    print("=== PHISHING ATTACK AWARENESS QUIZ ===")
    score = 0
    for i, msg in enumerate(SAMPLE_MESSAGES, start=1):
        print(f"\n--- Message {i} ---")
        print(f"From: {msg['from']}\nSubject: {msg['subject']}\nBody: {msg['body']}")
        answer = input("Is this PHISHING or LEGITIMATE? (p/l): ").strip().lower()
        correct = (answer == "p" and msg["is_phishing"]) or (answer == "l" and not msg["is_phishing"])

        if correct:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Incorrect. This is actually {'PHISHING' if msg['is_phishing'] else 'LEGITIMATE'}.")

        if msg["is_phishing"]:
            print("Red flags:")
            for flag in msg["red_flags"]:
                print(f"   - {flag}")

    print(f"\nScore: {score}/{len(SAMPLE_MESSAGES)}")

if __name__ == "__main__":
    run_quiz()