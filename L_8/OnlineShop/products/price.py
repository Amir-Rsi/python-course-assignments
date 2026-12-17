"""
Created on Fri Dec 11 20:28:22 2026

@author: Amir Rasuli
assignment #3
"""
def calculate_price(price, quantity):
    """
    this is a function to calculate the final price of products purchased.
    """
    try:
        if not isinstance(price, int) or not isinstance(quantity, int):
            raise TypeError ("lotfan adad vared konid")
        if price <=0 or quantity <0:
            raise ValueError ("adad nemitavand 0 ya manfi bashad")
        return price * quantity
    except (ValueError, TypeError) as e:
        print(e)
        