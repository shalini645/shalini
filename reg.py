import pandas as pd

file = "users_dataset.csv"

def register():

    # Load existing dataset
    try:
        df = pd.read_csv(file)
    except:
        df = pd.DataFrame(columns=["username","password","email"])

    print("===== USER REGISTRATION =====")

    username = input("Enter Username: ")
    password = input("Enter Password: ")
    email = input("Enter Email: ")

    # Check if username already exists
    if username in df["username"].values:
        print("Username already exists ❌")
        return

    # Create new user
    new_user = pd.DataFrame({
        "username":[username],
        "password":[password],
        "email":[email]
    })

    # Add to dataset
    df = pd.concat([df,new_user], ignore_index=True)

    # Save file
    df.to_csv(file,index=False)

    print("Registration Successful ✅")


register()