import database

def login():
    print(" user login ")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if username in database.user_db and database.user_db[username] == password:
        database.current_user = username
        print(f"Login successful! Welcome, {username}")
        
        return True
    else:
        print("Invalid username or password.")
        return False