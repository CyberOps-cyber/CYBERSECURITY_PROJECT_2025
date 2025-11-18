# Created by: CyberOps 
# Created on: 2025-08-06
# Created for: CYBERSECURITY_PROJECT
# This program simulates a basic port scanner

import random

def simulate_port_scan(ports):
    print("\n🔍 Simulated Port Scan Results:\n")
    for port in ports:
        status = random.choice(["open", "closed"])
        print(f"Port {port}: {status}")

# Ask user to enter ports (comma-separated)
user_input = input("Enter ports to scan (e.g., 21,22,80,443): ")
# Split and convert to list of integers
ports = [int(p.strip()) for p in user_input.split(",") if p.strip().isdigit()]

# Run the simulated scan
simulate_port_scan(ports)
