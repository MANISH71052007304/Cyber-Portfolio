import os

# Path to Ubuntu authentication logs
LOG_FILE = "/var/log/auth.log"

def check_failed_logins():
    print("--- Scanning for failed login attempts ---")
    try:
        with open(LOG_FILE, "r") as f:
            for line in f:
                if "Failed password" in line:
                    print(f"ALERT: {line.strip()}")
    except PermissionError:
        print("Error: Run this script with 'sudo' to access system logs.")

if __name__ == "__main__":
    check_failed_logins()
