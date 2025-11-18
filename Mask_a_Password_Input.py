# Mask a Password Input Script
# This script securely collects a password input from the user without displaying it on the screen.
# Author: CyberOps 
# Date: 2025-08-06
# Version: 1.0

import getpass

# Ask user to input password securely (hidden input)
password = getpass.getpass("Enter your password (input will be hidden): ")

print("✅ Password received securely!")
print("Your password is:", password)
