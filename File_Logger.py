# File Logger
# Author: CyberOps 
# Date: 2025-08-06
# Version: 1.0
# Description: This script logs user input to a file named "log.txt".

def log_user_input():
    print("Simple File Logger")
    
    # Collect user input
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    message = input("Enter your message: ")

    # Open file in append mode
    with open("log.txt", "a") as file:
        file.write("------ New Entry ------\n")
        file.write(f"Name: {name}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Message: {message}\n")
        file.write("------------------------\n\n")

    print("✅ Your info has been saved to log.txt")

# Run it
log_user_input()
