"""
Created on Sat Dec 12 21:52:25 2026

@author: Amir Rasuli
Assignment #4
"""

def validate_username(username):
    if len(username) >= 4:
        return True
    else:
        return False


def validate_password(password):
    if len(password) >= 8:
        return True
    else:
        return False
