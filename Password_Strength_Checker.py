# Password Strength Checker Script
# This script checks the strength of a password based on specific criteria.
# Author: CyberOps 
# Date: 2025-08-06
# Version: 1.0

import re

# Challenge 1: Password Strength Checker
def is_strong_password(password):
    length = len(password) >= 8
    upper = re.search(r"[A-Z]", password)
    lower = re.search(r"[a-z]", password)
    digit = re.search(r"\d", password)
    special = re.search(r"[!@#$%^&*()]", password)


    if all([length, upper, lower, digit, special]):
        return True
    return False

# Ask user for input
Name= input("Enter your name: ")
print(f"Hello, {Name}! Let's check your password strength.")
password = input("Enter your password: ")


# Check and respond
if is_strong_password(password):
    print("✅ Strong password!")
else:
    print("🤣🤣 Weak password. Include at least 8 characters, uppercase, lowercase, number, and special character.")

