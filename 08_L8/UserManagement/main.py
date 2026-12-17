"""
Created on Sat Dec 12 21:52:25 2026

@author: Amir Rasuli
Assignment #4
"""

from messages import welcome
from users.validation import validate_username, validate_password
from users.registration import register
from reports.report import show_report


if __name__ == "__main__":

    welcome()

    username = input("Username: ")
    password = input("Password: ")

    username_status = validate_username(username)
    password_status = validate_password(password)

    print("Username:", "Valid" if username_status else "Invalid")
    print("Password:", "Valid" if password_status else "Invalid")

    status = register(username, password)

    show_report(username, status)