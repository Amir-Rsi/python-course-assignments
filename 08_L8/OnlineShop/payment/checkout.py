"""
Created on Fri Dec 11 20:28:22 2026

@author: Amir Rasuli
assignment #3
"""
from products.price import calculate_price
from products.discount import apply_discount


def checkout(price, quantity, percent):
    total = calculate_price(price, quantity)
    final_price = apply_discount(total, percent)
    
    return {"product price : ": price,
            "Quantity: ": quantity,
            "total price: ": total,
            "discount: ": percent,
            "final price: ": final_price
            }

