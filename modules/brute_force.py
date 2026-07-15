import hashlib
import itertools
import string
import time

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def brute_force_crack(target_hash: str, charset: str, max_length: int):
    attempts = 0
    start = time.time()
    for length in range(1, max_length + 1):
        for combo in itertools.product(charset, repeat=length):
            attempts += 1
            guess = "".join(combo)
            if hash_password(guess) == target_hash:
                return guess, attempts, time.time() - start
    return None, attempts, time.time() - start

def estimate_crack_time(password: str, guesses_per_second: float = 1_000_000_000):
    charset_size = 0
    if any(c.islower() for c in password): charset_size += 26
    if any(c.isupper() for c in password): charset_size += 26
    if any(c.isdigit() for c in password): charset_size += 10
    if any(not c.isalnum() for c in password): charset_size += 32
    if charset_size == 0: charset_size = 26

    total_combinations = charset_size ** len(password)
    return total_combinations / guesses_per_second

def format_duration(seconds: float) -> str:
    intervals = (
        ("centuries", 60 * 60 * 24 * 365 * 100),
        ("years", 60 * 60 * 24 * 365),
        ("days", 60 * 60 * 24),
        ("hours", 60 * 60),
        ("minutes", 60),
        ("seconds", 1),
    )
    if seconds < 1:
        return "less than a second"
    for name, count in intervals:
        value = seconds / count
        if value >= 1:
            return f"~{value:,.1f} {name}"
    return f"{seconds} seconds"

def run_demo():
    print("=== BRUTE FORCE ATTACK DEMONSTRATION ===")
    weak_password = input("Enter a SHORT weak password (max 4 lowercase letters/digits): ").strip()

    if len(weak_password) > 4 or not all(c.islower() or c.isdigit() for c in weak_password):
        print("⚠️  Please limit this to <= 4 lowercase letters/digits.")
        return

    target_hash = hash_password(weak_password)
    charset = string.ascii_lowercase + string.digits

    print(f"Target hash: {target_hash}")
    found, attempts, elapsed = brute_force_crack(target_hash, charset, max_length=4)

    if found:
        print(f"💥 CRACKED! Password = '{found}' in {attempts:,} attempts, {elapsed:.4f}s")

    strong_example = "Tr7!kQz9"
    est_seconds = estimate_crack_time(strong_example)
    print(f"\nStrong password '{strong_example}' would take: {format_duration(est_seconds)}")

if __name__ == "__main__":
    run_demo()