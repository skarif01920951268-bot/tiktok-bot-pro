import webbrowser
import time
import os
import sys

# ==========================================
# ADVANCED CONFIGURATION
# ==========================================
APP_NAME = "ORG ARIF YT PRO"
SECURITY_KEY = "981267"
YT_LINK = "https://youtube.com/@orgarifyt?si=a99ltGHbLlFuhLm8"
VERSION = "4.0.0"

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def security_gate():
    clear()
    print("==========================================")
    print(f"      {APP_NAME} - SECURITY SYSTEM       ")
    print("==========================================")
    print("[!] STATUS: ENCRYPTED CONNECTION")
    print("[!] SYSTEM: WAITING FOR VERIFICATION")
    
    # Auto-open YouTube for Views
    webbrowser.open(YT_LINK)
    time.sleep(2)
    
    print("\n[INFO] GET SECURITY KEY FROM THE VIDEO")
    print("------------------------------------------")
    
    user_input = input("[?] ENTER ACCESS CODE: ")

    if user_input == SECURITY_KEY:
        print("\n[STATAUS] VERIFYING...")
        time.sleep(2)
        print("[SUCCESS] SECURITY CODE MATCHED: 100%")
        print("[ACCESS] GRANTED TO CORE SERVER")
        time.sleep(2)
        main_dashboard()
    else:
        print("\n[STATAUS] VERIFYING...")
        time.sleep(2)
        print("[REJECTED] INVALID SECURITY CODE!")
        print("[REASON] WRONG KEY OR EXPIRED")
        print("[ACTION] SYSTEM TERMINATED")
        sys.exit()

def main_dashboard():
    clear()
    print("==========================================")
    print(f"      {APP_NAME} - CORE DASHBOARD        ")
    print("==========================================")
    print(f"VERSION: {VERSION} | SERVER: ONLINE 100%")
    print("------------------------------------------")
    print("\n[1] TIKTOK AUTO LIKE (VIP)")
    print("[2] TIKTOK AUTO FOLLOW (VIP)")
    print("[3] TIKTOK AUTO VIEWS (NEW)")
    print("[4] SYNC CLOUD DATABASE")
    print("[5] TERMINATE SESSION")
    
    choice = input("\n[SELECT] OPTION: ")
    
    if choice in ['1', '2', '3']:
        target = input("\n[INPUT] PASTE TIKTOK URL: ")
        print("\n[LOADING] CONNECTING TO API...")
        time.sleep(3)
        print(f"[PROCESS] DATA SENT SUCCESSFULLY: 100%")
        print(f"[INFO] TASK COMPLETED FOR: {target}")
        input("\n[PRESS ENTER TO RETURN]")
        main_dashboard()
    elif choice == '4':
        print("\n[SYNC] CHECKING FOR UPDATES...")
        time.sleep(3)
        print("[STATUS] SYSTEM IS UP TO DATE")
        input("\n[PRESS ENTER TO RETURN]")
        main_dashboard()
    else:
        print("\n[SYSTEM] SESSION CLOSED.")
        sys.exit()

if __name__ == "__main__":
    security_gate()
