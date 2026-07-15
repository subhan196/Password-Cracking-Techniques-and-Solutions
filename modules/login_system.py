import hashlib
from modules.password_policy import check_password_strength

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

class LoginSystem:
    MAX_ATTEMPTS = 5

    def __init__(self):
        self.users = {}
        self.failed_attempts = {}
        self.locked_accounts = {}

    def register(self, username: str, password: str) -> bool:
        if username in self.users:
            print("❌ Username already exists.")
            return False

        is_strong, problems = check_password_strength(password)
        if not is_strong:
            print("❌ Cannot register - password is not strong enough:")
            for p in problems:
                print(f"   - {p}")
            return False

        self.users[username] = hash_password(password)
        self.failed_attempts[username] = 0
        self.locked_accounts[username] = False
        print(f"✅ User '{username}' registered successfully.\n")
        return True

    def login(self, username: str, password: str) -> bool:
        if username not in self.users:
            print("❌ No such user.")
            return False

        if self.locked_accounts.get(username):
            print(f"🔒 Account '{username}' is LOCKED. Contact an administrator.")
            return False

        if hash_password(password) == self.users[username]:
            self.failed_attempts[username] = 0
            print(f"✅ Login successful. Welcome, {username}!")
            return True
        else:
            self.failed_attempts[username] += 1
            remaining = self.MAX_ATTEMPTS - self.failed_attempts[username]

            if self.failed_attempts[username] >= self.MAX_ATTEMPTS:
                self.locked_accounts[username] = True
                print(f"❌ Incorrect password. 🔒 Account LOCKED after {self.MAX_ATTEMPTS} failed attempts.")
            else:
                print(f"❌ Incorrect password. {remaining} attempt(s) remaining.")
            return False

    def reset_account(self, username: str):
        if username in self.users:
            self.failed_attempts[username] = 0
            self.locked_accounts[username] = False
            print(f"🔓 Account '{username}' has been unlocked and reset.")
        else:
            print("❌ No such user.")