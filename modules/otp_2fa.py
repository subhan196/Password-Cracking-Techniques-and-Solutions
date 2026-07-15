import random
import time

class OTPManager:
    def __init__(self, validity_seconds: int = 60):
        self.validity_seconds = validity_seconds
        self._otp = None
        self._generated_at = None
        self._used = False

    def generate_otp(self) -> str:
        self._otp = f"{random.randint(0, 999999):06d}"
        self._generated_at = time.time()
        self._used = False
        print(f"\n📩 [Simulated SMS/Email] Your OTP code is: {self._otp}")
        print(f"   (Valid for {self.validity_seconds} seconds, one-time use only)\n")
        return self._otp

    def verify_otp(self, code: str) -> bool:
        if self._otp is None:
            print("❌ No OTP has been generated yet.")
            return False
        if self._used:
            print("❌ This OTP has already been used.")
            return False
        if time.time() - self._generated_at > self.validity_seconds:
            print("❌ OTP has expired. Please request a new one.")
            return False
        if code.strip() == self._otp:
            self._used = True
            print("✅ OTP verified successfully. 2FA passed!")
            return True
        print("❌ Incorrect OTP.")
        return False

def two_factor_login(otp_manager: OTPManager, max_attempts: int = 3) -> bool:
    otp_manager.generate_otp()
    for attempt in range(1, max_attempts + 1):
        code = input(f"Enter the OTP code (attempt {attempt}/{max_attempts}): ")
        if otp_manager.verify_otp(code):
            return True
    print("❌ Too many incorrect OTP attempts. Login denied.")
    return False