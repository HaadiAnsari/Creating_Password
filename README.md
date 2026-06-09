# Password Validator and Login System

A simple Python command-line program that lets a user create a password, checks whether the password meets basic security requirements, and then allows the user to log in with the password they created.

## Features

* Checks if the password is between 10 and 20 characters long
* Requires at least 1 special character
* Requires at least 1 number
* Repeats the password creation process until the password is valid
* Allows the user to log in after creating a valid password
* Keeps asking for the password until the correct one is entered

## Password Requirements

The password must:

* Be at least 10 characters long
* Be no more than 20 characters long
* Include at least one number
* Include at least one special character

Special characters allowed:

```python
! @ # $ % ^ & * ( ) - +
```

## How It Works

1. The program explains the password requirements.
2. The user creates a password.
3. The program checks if the password meets all requirements.
4. If something is missing, the program tells the user what to fix.
5. Once the password is valid, the program saves it during the session.
6. The user is then asked to log in.
7. If the password is incorrect, the program asks the user to try again.
8. If the password is correct, the user is logged in successfully.

## Example Output

```text
Must be between 10 and 20 characters long, inclusive
Must contain at least 1 special character
Must contain at least 1 number
Create a password: hello123
You are missing a special character!
Create a password: hello123!
Password is too short!
Create a password: hello12345!
Password created successfully!
Time to log in
Enter your password: hello12345!
Logged in successfully!
```

## Technologies Used

* Python
* Command-line input and output
* Loops
* Lists
* Conditional statements

## What I Learned

Through this project, I practiced using Python fundamentals such as loops, conditionals, lists, user input, and password validation logic. I also learned how to keep checking user input until it meets specific requirements.

## Future Improvements

Some possible improvements for this project include:

* Hiding the password while the user types
* Giving the user a limited number of login attempts
* Checking for uppercase and lowercase letters
* Storing passwords more securely
* Organizing the code into functions
* Adding a menu system

## How to Run

1. Make sure Python is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in a terminal.
4. Run the file using:

```bash
python password_validator.py
```

## Author

Created by Haadi Ansari
