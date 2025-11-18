import socket

def scan_one_port():
    port = int(input("Enter the port to scan: "))
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(2)
        result = s.connect_ex(("localhost", port))
        if result == 0:
            print(f"Port {port} is open")
        else:
            print(f"Port {port} is closed")
def scan_port_multiple_ports():
    port_range = list(map(int, input("Enter the port range (e.g. 1-1024): ").split("-")))
    for port in range(port_range[0], port_range[1] + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2)
            result = s.connect_ex(("localhost", port))
            if result == 0:
                print(f"Port {port} is open")
            else:
                print(f"Port {port} is closed")
if __name__ == "__main__":
    choice = input("Do you want to scan a single port or a range? (1port/more then 1port): ").strip().lower()
    if choice == "1":
        scan_one_port()
    elif choice == "more":
        scan_port_multiple_ports()
    else:
        print("Invalid choice. Please enter '1' for single port or 'more then 1port' for multiple ports.")
        # Exit the script if the choice is invalid
        exit(0)
    loop = input("Do you want to scan another port? (y/n): ").strip().lower()
    while loop == 'y':
        choice = input("Do you want to scan a single port or a range? (1port/more then 1port): ").strip().lower()
        if choice == "1":
            scan_one_port()
        elif choice == "more then 1port":
            scan_port_multiple_ports()
        else:
            print("Invalid choice. Please enter '1' for single port or 'more then 1port' for multiple ports.")
            break
        loop = input("Do you want to scan another port? (y/n): ").strip().lower()
    print("Port scanning completed.")
    print("Thank you for using the port scanner.")