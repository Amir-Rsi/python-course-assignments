"""
Created on Fri Dec 11 20:28:22 2026

@author: Amir Rasuli
assignment #2
"""
def calculate_average(scores:list):
    """
    this function is used to calculate a list average.
    Parameters
    ----------
    scores : TYPE List
    Returns 
    -------
    dict
        the average.
    Raises
    ------
    ValueError
        the list can't be empty.
    """
    try:
        if not scores:
            raise ValueError("The list cannot be empty")

        average = sum(scores) / len(scores)

        return {"average": average}

    finally:
        print("Analysis finished.")


zarf1 = calculate_average(scores=[18, 15, 20, 12, 15])
print(zarf1)

#============================================================       
#============================================================
#============================================================

def get_statistics(scores:list):
    """
    this funtion is used to give students status.
    Parameters
    ----------
    scores : TYPE List
        a list of numbers to analyze.
    Returns
    -------
    dict
        returns average, highest and lowest scores.

    Raises
    ------
    ValueError
        all inputs must be grades only.
    TypeError
        all grades must be between 0 and 20.
    """
    try:
        if not scores:
            raise ValueError("liste nomarat nemitavanad khali bashad")

        lowest_score = scores[0]
        highest_score = scores[0]

        for score in scores:

            if not isinstance(score, int):
                raise TypeError("Scores must be integers")

            if score < 0 or score > 20:
                raise ValueError("Scores must be between 0 and 20")

            if score > highest_score:
                highest_score = score

            if score < lowest_score:
                lowest_score = score

        average = sum(scores) / len(scores)

        return {
            "average": average,
            "highest score": highest_score,
            "lowest score": lowest_score
        }

    finally:
        print("Analysis finished.")


result = get_statistics([18, 15, 20, 12, 15])
print(result)        

#============================================================
#============================================================
#============================================================
def check_status(average:int, passing_score=10):
    """
    this function is used to give student grades status.
    """
    if average >= passing_score:
        return "ُStatus: Passed"
    else:
        return "Status: Failed"  

    
zarf3 = check_status(16, passing_score=10)
print (zarf3)
