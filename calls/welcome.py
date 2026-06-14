import json
import getpass
import sys
import os

USER_CONFIG = os.path.join(os.path.dirname(__file__), 'user.json')

def show_banner():
    print(r"""
  ____  _   _ _____ _     _       ___  ____  
 / ___|| | | | ____| |   | |     / _ \/ ___| 
 \___ \| |_| |  _| | |   | |    | | | \___ \ 
  ___) |  _  | |___| |___| |___ | |_| |___) |
 |____/|_| |_|_____|_____|_____| \___/|____/ 
                       - developed by skee
    """)

def setup():
    show_banner()
    print("First time setup. Please configure your profile.\n")
    
    name = input("Enter your name: ")
    user = input("Enter a username: ")
    pswd = getpass.getpass("Enter a password: ")
    
    data = {
        "user": user,
        "pswd": pswd,
        "name": name
    }
    
    with open(USER_CONFIG, 'w') as file:
        json.dump(data, file, indent=4)
        
    print("\nSetup complete. Please restart...\n")
    print("Press Enter to exit...")
    exit()

def login(data):
    show_banner()
    print(f"Welcome back, {data['name']}!\n")
    
    attempts = 3
    while attempts > 0:
        user_input = input("Username: ")
        pswd_input = getpass.getpass("Password: ")
        
        if user_input == data["user"] and pswd_input == data["pswd"]:
            print("\nAccess granted.\n")
            return
        else:
            attempts -= 1
            print(f"Invalid credentials. {attempts} attempts remaining.\n")
            
    print("Access denied.")
    sys.exit()