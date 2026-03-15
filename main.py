import pandas as pd

file = "users_dataset.csv"

# Load dataset
try:
    df = pd.read_csv(file)
except:
    df = pd.DataFrame(columns=["username", "password", "email"])
    df.to_csv(file, index=False)


def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    user = df[(df["username"] == username) & (df["password"] == password)]

    if not user.empty:
        print("Login Successful ✅")
    else:
        print("Invalid Username or Password ❌")


def register():
    global df
    username = input("Create Username: ")
    password = input("Create Password: ")
    email = input("Enter Email: ")

    new_user = pd.DataFrame({
        "username": [username],
        "password": [password],
        "email": [email]
    })

    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv(file, index=False)

    print("Registration Successful ✅")


while True:
    print("\n===== MAIN MENU =====")
    print("1. Login")
    print("2. Register")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        login()

    elif choice == "2":
        register()

    elif choice == "3":
        print("Thank you for using the system 👋")
        break

    else:
        print("Invalid choice ❌")