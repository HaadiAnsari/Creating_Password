import time

special_characters = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "+"]
numbers = ["1","2","3","4","5","6","7","8","9","0"]

password_set = False

time.sleep(0.5)
print("Must be between 10 and 20 characters long, inclusive")
time.sleep(0.5)
print("Must contain at least 1 special character")
time.sleep(0.5)
print("Must contain at least 1 number")
time.sleep(0.5)

setting_up_password = input("Create a password: ")

while not password_set:
    char_missing = 0
    numbers_missing = 0
    for char in special_characters:
        if char not in setting_up_password:
            char_missing += 1

    for num in numbers:
        if num not in setting_up_password:
            numbers_missing += 1

    if char_missing == 12:
        time.sleep(0.5)
        print("You are missing a special character!")
        setting_up_password = input("Create a password: ")

    elif numbers_missing == 10:
        time.sleep(0.5)
        print("You are missing a number!")
        setting_up_password = input("Create a password: ")

    elif len(setting_up_password) < 10:
        time.sleep(0.5)
        print("Password is too short!")
        setting_up_password = input("Create a password: ")

    elif len(setting_up_password) > 20:
        time.sleep(0.5)
        print("Password is too long!")
        setting_up_password = input("Create a password: ")

    else:
        time.sleep(0.5)
        print("Password created successfully!")
        password_set = True

print("Time to log in")
time.sleep(1)
logging_in = input("Enter your password: ")

entering_password = False

while not entering_password:
    if logging_in == setting_up_password:
        print("Logged in successfully!")
        break

    else:
        print("Incorrect Password! Try again")
        logging_in = input("Enter your password: ")




