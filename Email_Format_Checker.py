# Created by: CyberOps 
# Created on: 2025-08-06
# Created for: CYBERSECURITY_PROJECT
# This is a program that checks if an email is valid or not.

import re

def is_valid_email(email):
    # Very basic regex for email format
    pattern = r'^[\w\.-]+@[\w\.-]+\.(com|org|net|edu|gov|mil)$'
    return re.match(pattern, email) is not None

# Ask user for email input
email = input("Enter an email address to check: ")

# Validate
if is_valid_email(email):
    print("✅ Valid email address!")
else:
    print("❌ Invalid email format.")
