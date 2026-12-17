"""
Created on Tue Dec 15 20:06:44 2026

@author: amirr
@author: Amir Rasuli
L9: Assignment #6
"""
"""
Username: Ali
Activation date (YYYY-MM-DD): 2026-12-01
Subscription duration: 30
"""

import datetime
import time

now = datetime.datetime.now()
print (now)  #2026/12/15

today = datetime.date.today()
print (today)  #2026/12/15

username = "Ali"

subscription_duration = 30 

Activation_date = "2026/12/01"


def get_activation_date(activation_date):
    try:
        activation_date = datetime.datetime.strptime(activation_date, '%Y/%m/%d')
        return activation_date

    except ValueError:
        raise ValueError("Date must match format YYYY/MM/DD")


activation_date = get_activation_date(Activation_date)


def calculate_expiration_date(activation_date, duration):
    expiration_date = activation_date + datetime.timedelta(days=duration)
    return expiration_date

expiration_date = calculate_expiration_date(activation_date, subscription_duration)

def calculate_elapsed_days(activation_date):
    elapsed_days = datetime.date.today() - activation_date.date()
    return elapsed_days

elapsed_days = calculate_elapsed_days(activation_date)
    
def calculate_remaining_days(expiration_date):
    days_remaining = (expiration_date.date() - datetime.date.today()).days
    return days_remaining

days_remaining = calculate_remaining_days(expiration_date)

def expiration_info(expiration_date):
    return {expiration_date.year, 
            expiration_date.month, 
            expiration_date.day
            }


def subscription_status(subscription_duration , days_remaining):

    if days_remaining > subscription_duration:
        status = "Not Started" 
        return status

    if days_remaining <1:
        status = "Expired"
        return status

    if days_remaining <= 7:
        status = "Expires Soon"
        return status
    
    if 7 < days_remaining < subscription_duration:
        status = "Active"
        return status 

status = subscription_status(subscription_duration, days_remaining)  
         
subscription_data = {
    "username": "Ali",
    "current_date": today,
    "activation_date": activation_date,
    "expiration_date": expiration_date,
    "duration": subscription_duration,
    "elapsed_days": elapsed_days,
    "remaining_days": days_remaining,
    "status": status
}

def show_report(data):
    print("===== Subscription Management =====")
    time.sleep(3)
    print(f"Username: {data['username']}")
    print(f"Current date: {data['current_date'].strftime('%Y/%m/%d')}")
    print(f"Activation date: {data['activation_date'].strftime('%Y/%m/%d')}")
    print(f"Expiration date: {data['expiration_date'].strftime('%Y/%m/%d')}")
    print(f"Subscription duration: {data['duration']} days ")
    print(f"Elapsed days: {data['elapsed_days']}")
    print(f"Remaining days: {data['remaining_days']}")
    print(f"Status: {data['status']}")
    print(f"Expiration year: {expiration_date.year}")
    print(f"Expiration month: {expiration_date.month}")
    print(f"Expiration day: {expiration_date.day}")

show_report(subscription_data)




