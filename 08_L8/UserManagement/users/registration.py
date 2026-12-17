"""
Created on Sat Dec 12 21:52:25 2026

@author: Amir Rasuli
Assignment #4
"""
from users.validation import validate_username , validate_password

def register(username, password):
    if validate_username(username) and validate_password(password):
        return True
    return False         

    

    