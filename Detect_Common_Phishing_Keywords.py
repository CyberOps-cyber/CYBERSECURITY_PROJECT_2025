# Detect_Common_Phishing_Keywords.py
# This script detects common phishing keywords in a given message or email.
# Author: CyberOps Jesse
# Date: 2025-08-06
# Version: 1.0

def detect_phishing_keywords(message):
    # List of known phishing words
    phishing_keywords = [
        "urgent", "click", "verify", "account", "password", 
        "login", "bank", "risk", "update", "security"
    ]
    
    found_keywords = []

    # Convert message to lowercase for case-insensitive matching
    message_lower = message.lower()

    for word in phishing_keywords:
        if word in message_lower:
            found_keywords.append(word)

    return found_keywords


# Ask user to paste suspicious email/message
user_input = input("Paste the suspicious message/email below:\n\n")

# Run detection
detected = detect_phishing_keywords(user_input)

# Display result
if detected:
    print("\n🚨 Warning! Possible phishing keywords found:")
    for word in detected:
        print(f" - {word}")
else:
    print("\n✅ No common phishing keywords detected.")
