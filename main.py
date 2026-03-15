from register import registers
from login import login
from logout import logout
import database

def main_menu():
    while True:
        print("\n--- ---- ---")
        status = f"Logged in as: {database.current_user}" if database.current_user else "Not logged in"
        print(status)
        print("1. Register")
        print("2. Login")
        print("3. Logout")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            registers()
        elif choice == '2':
            login()
        elif choice == '3':
            logout()
        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()