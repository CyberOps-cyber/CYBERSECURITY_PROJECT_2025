# Simple Caesar Cipher Encoder/Decoder
# Author: CyberOps 
# Date: 2025-08-06
# Version: 1.0
# Description: This script allows users to encrypt or decrypt messages using the Caesar cipher technique.

def caesar_cipher(text, shift, mode="encrypt"):
    result = ""

    # Adjust shift for decryption
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            result += char  # Keep punctuation and spaces
    return result

def get_user_choice():
    print("Choose an option:")
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    choice = input("Enter 1 or 2: ")
    return choice

# Main program
choice = get_user_choice()

if choice in ['1', '2']:
    message = input("Enter the message: ")
    
    while True:
        try:
            shift = int(input("Enter the shift key (number): "))
            break
        except ValueError:
            print("❌ Please enter a valid number for the shift key.")

    if choice == '1':
        encrypted = caesar_cipher(message, shift, mode="encrypt")
        print("🔐 Encrypted message:", encrypted)
    else:
        decrypted = caesar_cipher(message, shift, mode="decrypt")
        print("🔓 Decrypted message:", decrypted)
else:
    print("❌ Invalid choice. Please restart the program.")
