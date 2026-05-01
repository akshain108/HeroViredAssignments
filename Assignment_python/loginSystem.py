def validate_login(username, password):
    loginStatus = True
    if len(username)<=5:
        print("Error: Username must be at least 5 characters")
        return False
    if len(password) <= 8:
        print("Error: Password must be at least 8 characters")
        return False
    else:
        for number in password:
            if number.isdigit():
                print("Login Successful")
                return True
        else:
            loginStatus = False
        if loginStatus == False:
            print("Error: Password must contain at least one digit")

print("Welcome to the portal sign up")
name = input("provide your username: ")
passkey = input("provide your password: ")

validate_login(name,passkey)