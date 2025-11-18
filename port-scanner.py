# port scanner script

import socket
# function
def port_scanner(target, ports):
    try:
        # create a socket object
        s = socket.socket(socket.AF_INET. socket.sock_stream)
        s.settimeout(0.5)
        # connect to the target on the specified port
        result = s.connect_ex((target, ports))
        if result == 0:
            print(f"[open] {ports}")
        else:
            print(f"[closed] {ports}")
            
            s.close()
    except Keyboar