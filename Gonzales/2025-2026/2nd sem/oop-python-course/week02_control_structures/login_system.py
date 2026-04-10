correct_username_vldg = "admin"
correct_password_vldg = "1234"
attempts_vldg = 0

while attempts_vldg < 3:
    userName_vldg = input("Enter username: ")
    password_vldg = input("Enter password: ")
    
    if userName_vldg == correct_username_vldg and password_vldg == correct_password_vldg:
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempts_vldg += 1

if attempts_vldg == 3:
    print("Account Locked")
