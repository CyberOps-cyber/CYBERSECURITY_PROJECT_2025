# Created by: CyberOps 
# Created on: 2025-08-06
# Created for: CYBERSECURITY_PROJECT
# Description: This script checks if an email address is in a valid format.

import base64

# Ask user for input
user_input = input("Enter a string to encode in Base64: ")

# Convert to bytes
input_bytes = user_input.encode('utf-8')

# Encode to Base64
encoded_bytes = base64.b64encode(input_bytes)

# Convert back to string for display
encoded_str = encoded_bytes.decode('utf-8')

# Show result
print("🔐 Base64-encoded output:", encoded_str)
