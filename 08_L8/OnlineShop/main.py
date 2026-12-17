"""
Created on Fri Dec 11 20:28:22 2026

@author: Amir Rasuli
assignment #3
"""
from utils import welcome
from payment.checkout import checkout

greetings = welcome("Amir")
print (greetings)

check_out = checkout(100,3,18)
print (check_out)


