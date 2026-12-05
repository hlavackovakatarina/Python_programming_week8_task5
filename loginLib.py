import hashlib

def main():
    print("Program starting.")
    program()
    print("\nProgram ending.")

def askChoiceForUserMenu():
    ask = input("Your choice: ")
    return ask

def showOptionForUserMenu():
    print("""User menu:
1 - View profile
2 - Change password
0 - Logout""")
    
def showOptions():
    print("""Options:
1 - Login
2 - Register
0 - Exit""")

def askChoice():
    choice = input("Your choice: ")
    return choice
    
def program():
    current_user = None
    while True:
        showOptions()
        choice = askChoice()
        if choice == "1":
            current_user = login()
            if current_user:
                break
        elif choice == "2":
            register()
        elif choice == "0":
            print("Exiting program.\n")
            return
        else:
            print("Unknown option!\n")
            
    while True:
        showOptionForUserMenu()
        ask = askChoiceForUserMenu()
        if ask == "1":
            print(f"Profile ID {current_user[0]} - {current_user[1]}\n")
        elif ask == "2":
            print("Changing password...\n")
        elif ask == "0":
            print("Logging out...\n")
            break
        else:
            print("Unknown option!\n")

def login(username=None, password=None):
    if username is None:
        username = input("Insert username: ")
    if password is None:
        password = input("Insert password: ")
        
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    
    user_info = checkCredentials(username, hashed_password)
    if user_info:
        print(f"Authentication successful!\n")
        return user_info
    else:
        print("Authentication failed!\n")
        return None

def checkCredentials(username, password):
    try:
        with open("credentials.txt", "r") as file:
            for line in file:
                parts = line.strip().split(";")
                if len(parts) == 3:
                    number, stored_username, stored_password = parts
                    if username == stored_username and password == stored_password:
                        return (number, stored_username)
    except FileNotFoundError:
        pass
    return None

def register(username=None, password=None):
    if username is None:
        username = input("Insert username: ")
    if password is None:
        password = input("Insert password: ")
        
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    writeCredentials(username, hashed_password)
    print("User registration completed!\n")

def viewProfile(username):
    try:
        with open("credentials.txt", "r") as file:
            for line in file:
                parts = line.strip().split(";")
                if len(parts) == 3:
                    number, stored_username, stored_password = parts
                    if username == stored_username:
                        return (number, stored_username)
    except FileNotFoundError:
        pass
    return None

def change_password(username, new_password):
    hashed_new_password = hashlib.md5(new_password.encode()).hexdigest()
    try:
        with open("credentials.txt", "r") as file:
            lines = file.readlines()
        
        updated_lines = []
        for line in lines:
            parts = line.strip().split(";")
            if len(parts) == 3:
                number, stored_username, stored_password = parts
                if stored_username == username:
                    updated_lines.append(f"{number};{username};{hashed_new_password}\n")
                else:
                    updated_lines.append(line)
            else:
                updated_lines.append(line)
                
        with open("credentials.txt", "w") as file:
            file.writelines(updated_lines)
    except FileNotFoundError:
        pass

def writeCredentials(username, password):
    user_id = 0
    try:
        with open("credentials.txt", "r") as file:
            user_id = len(file.readlines())
    except FileNotFoundError:
        pass
        
    with open("credentials.txt", "a") as file:
        file.write(f"{user_id};{username};{password}\n")

def readFile():
    try:
        with open("credentials.txt", "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("File not found.")

if __name__ == "__main__":
    main()