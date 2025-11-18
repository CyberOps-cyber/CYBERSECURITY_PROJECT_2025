# Created by: CyberOps
# Created on: 2025-08-06
# Created for: CYBERSECURITY_PROJECT
# This program validates an IP address
def is_valid_ipv4(ip):
    parts = ip.strip().split(".")

    # Check if the IP address has exactly 4 parts
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit() or not 0 <= int(part) <= 255:
            return False
        if len(part) > 1 and part[0] == '0':
            return False
    return True
#ask user for input ip address
ip_address = input("Enter an IPv4 address: ")

#validate the ip address
if is_valid_ipv4(ip_address):
    print(f"{ip_address} is a valid IPv4 address.") 
else:
    print(f"{ip_address} is not a valid IPv4 address.")
