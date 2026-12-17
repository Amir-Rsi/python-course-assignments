"""
Created on Sun Dec 13 23:29:58 2026

@author: Amir Rasuli
L9: Assignment #6
"""
import random

players = ["Ali", "Sara", "Reza", "Amir", "Neda"]

random.shuffle(players)

results = {}
for player in players:
    dices = []
    for i in range(3):
        dices.append(random.randint(1, 6))
    results[player] = dices
print("===== Dice Tournament =====")
highest_score = 0
winners = []
winner = ""
for player, numbers in results.items():
    score = sum(numbers)
    print(f"{player}: {numbers} -> Score: {score}")
    if score > highest_score:
        highest_score = score
        winners.clear()
        winners.append(player)
    elif score == highest_score:
        winners.append(player)
    winner = random.choice(winners)
print (f"winner: {winner}")

winner_prize = int(random.uniform(100, 500))
print (f"winner's prize : ${winner_prize}")

lucky_player = random.choice(players)
print(f"Lucky Player: {lucky_player}")

prizes = ["Bronze", "silver", "gold"]
lucky_prize = random.choices(prizes,weights=[70,25,5])
print(f"Lucky Prize : {lucky_prize}")
#==================================================================================
#==================================================================================
#==================================================================================
print(random.randint(1, 100)) #48 #64 #31
print(random.randint(1, 100)) #28 #78 #40
print(random.randint(1, 100)) #92 #50 #7


random.seed(42)
print(random.randint(1, 100)) #82 #82 #82
print(random.randint(1, 100)) #15 #15 #15
print(random.randint(1, 100)) #4  #4  #4

#==================================================================================
print(int(random.gauss(25, 2)))  #26
print(int(random.gauss(25, 2)))  #24
print(int(random.gauss(25, 2)))  #28
print(int(random.gauss(25, 2)))  #25
print(int(random.gauss(25, 2)))  #23

#==================================================================================

winner_prize = int(random.uniform(100, 500))
chance = random.random()
if chance < 0.1:
    winner_prize*=2
    print("prize doubled!")
    print(f"final prize: {winner_prize}")
else:
    print(f"final prize: {winner_prize}")


