import database

def registers():
    print("user registration")
    username = input("Enter username: ").strip()

    if username in database.user_db:
        print("Error: Username already exist!")
        return False
    
    password = input("Enter password: ").strip()
    database.user_db[username] = password
    print(f"User registered successfully! {username}")
    return True

