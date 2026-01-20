from passlib.context import CryptContext
import sys

print("Checking bcrypt...")
try:
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    h = pwd_context.hash("admin123")
    print(f"HASH OK: {h}")
except Exception as e:
    print(f"ERROR FATAL: {e}")
    sys.exit(1)
