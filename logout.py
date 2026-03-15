import database

def logout():
    if database.current_user:
        print(f"{database.current_user} logged out successfully.")
        database.current_user = None
    else:
        print("No user is currently logged in.")