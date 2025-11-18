# Created by: CyberOps
# Created on: 2025-08-06
# Created for: CYBERSECURITY_PROJECT
# This program is a password checker that checks if the password is weak or strong

def is_weak(password):
    # Weak if less than 6 characters
    if len(password) < 6:
        return True
    # Weak if all letters or all digits
    if password.isalpha() or password.isdigit():
        return True
    return False

# Example list of passwords
passwords = [
    "123456",
    "password",
    "abc",
    "abc123",
    "123",
    "securePass!",
    "111111",
    "onlyletters",
    "987654321"
]

print("🔍 Weak passwords found:\n")

for pwd in passwords:
    if is_weak(pwd):
        print(f"❌ {pwd}")
    else:
        print(f"✅ {pwd} is strong enough")