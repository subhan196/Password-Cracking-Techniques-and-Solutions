from modules.login_system import LoginSystem
from modules.otp_2fa import OTPManager, two_factor_login
from modules import brute_force
from modules import phishing_awareness

login_system = LoginSystem()

def register_flow():
    print("\n--- Register a New User ---")
    username = input("Choose a username: ").strip()
    password = input("Password (8+ chars, capital, number, special sign): ")
    login_system.register(username, password)

def login_flow():
    print("\n--- Login ---")
    username = input("Username: ").strip()
    password = input("Password: ")

    if not login_system.login(username, password):
        return

    print("\nPassword verified. Now completing 2-Factor Authentication...")
    otp_manager = OTPManager(validity_seconds=60)
    if two_factor_login(otp_manager):
        print(f"\n🎉 Full login successful for '{username}'. Access granted.\n")
    else:
        print(f"\n🚫 Login denied for '{username}' - 2FA failed.\n")

def admin_unlock_flow():
    print("\n--- Admin: Unlock an Account ---")
    username = input("Username to unlock: ").strip()
    login_system.reset_account(username)

def main_menu():
    while True:
        print("\n1. Register  2. Login  3. Brute Force Demo  4. Phishing Quiz  5. Unlock Account  6. Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1": register_flow()
        elif choice == "2": login_flow()
        elif choice == "3": brute_force.run_demo()
        elif choice == "4": phishing_awareness.run_quiz()
        elif choice == "5": admin_unlock_flow()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main_menu()