"""
Created on Fri Dec 11 20:28:22 2026

@author: Amir Rasuli
assignment #3
"""
def apply_discount(price:int, percent:int):
    try:
        """
        this is a function to calculate final price after deducting discount.
        
        """
        if not isinstance(price, int) or not isinstance(percent, int):
            raise TypeError ("lotfan adad vared konid")
        if price <=0 or percent <0:
            raise ValueError ("adad nemitavand 0 ya manfi bashad")
        return price - (price * (percent*0.01))
    except (ValueError, TypeError) as e:
        print(e)
