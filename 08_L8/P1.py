"""
Created on Wed Dec  9 18:21:03 2026

@author: Amir_Rasuli

L8 Assignments
"""
def deposit(balance:int, amount:int):
    """
    a simple function to calculate the new balance.
    Parameters
    ----------
    balance : int
        enter number>0.
    amount : int
        enter number>0.

    Returns balance + amount
    -------
    TYPE
        int.

    Raises
    ------
    ValueError
        enter a number >0.
    TypeError
        enter a number.
    """
    try:
        if not isinstance(balance, int) or not isinstance(amount, int):
            raise TypeError("lotfan adad vared konid")
        if balance <= 0 or amount <= 0:
            raise ValueError("adad nemitavanad sefr ya manfi bashad")
        return {"Remaining balance: ", balance + amount}
    except (ValueError, TypeError) as e:
        print(e)
    finally:
        print("Operation finished.")

zarf = deposit(100, 50)
print(zarf)

#===================================================================
#===================================================================
#===================================================================

def withdraw(balance: int, amount: int):
    """
    this function is used to calculate the new balance after withdraw.
    Parameters
    ----------
    balance : int
        your initial balance.
    amount : int
        the amount you'd want to withdraw.

    Returns balance - amount
    -------
    TYPE
        iteger.

    Raises
    ------
    TypeError
        if you put anything other than a proper number it raises TypeError.
    ValueError
        if you put 0 or a negative number it raises ValueError.
    """
    try:
        if not isinstance(balance, int) or not isinstance(amount, int):
            raise TypeError("lotfan adad vared konid")
    
        if balance <= 0 or amount <= 0:
            raise ValueError("adad nemitavanad sefr ya manfi bashad")
    
        if amount > balance:
            raise ValueError("mablaghe bardashti az mojudi bishtar ast")
        return {"initial balance: ": balance,
                "withdraw amount: ": amount,
                "remaining balance: ": balance - amount
                }
    
    except (ValueError, TypeError) as e:
        print(e)
    finally:
        print("Operation finished.")

zarf2 = withdraw(100,200)
print (zarf2)

#===================================================================
#===================================================================
#===================================================================

def transfer(balance:int, amount:int, fee=500):
    """
    this function is used to calculate the new balance 
    after withdraw (considering the amount of transaction fee).
    Parameters
    ----------
    balance : int
        your initial balance.
    amount : int
        the amount you'd want to withdraw.
    fee : the cost of every transaction.

    Returns balance - (amount+fee)
    -------
    TYPE
        integer.

    Raises
    ------
    TypeError
        if you put anything other than a proper number it raises TypeError.
    ValueError
        if you put 0 or a negative number it raises ValueError.
    """
    try:
        if not isinstance (balance,int) or not isinstance(amount, int) or not isinstance(fee,int):
            raise TypeError("lotfan adad vared konid!") 
        if balance <= 0 or amount <= 0 or fee < 0:
            raise ValueError("adad nemitavanad sefr ya manfi bashad")
        if balance < (amount+fee) :
            print ("initial balance: ", balance,
                    "withdraw amount: ", amount
                    )
            raise ValueError("mojudi kam ast")
        return {"initial balance: ": balance,
                "withdraw amount: ": amount,
                "transaction fee: ": fee,
                "total deduction: ": amount + fee,
                "remaining balance: ": balance - (amount+fee)
                }
    except (ValueError, TypeError) as e:
        print(e)
    finally:
        print("Operation finished.")
        

zarf3 = transfer(balance=1000, amount=2000, fee=500)
print (zarf3)