import socket

target = "127.0.0.1" # Scanning your own machine (localhost)
ports = [21, 22, 80, 443, 3306, 8080]

print(f"--- Scanning {target} for common open ports ---")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1) # Don't wait too long
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"[+] Port {port} is OPEN")
    else:
        print(f"[-] Port {port} is closed")
    s.close()
