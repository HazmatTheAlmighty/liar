from game_functs import *
from strategies import *
import random

# Run a match between two strategies N times, keep a running total of which one wins how many times, return them as a tuple
def run_match(strat1, strat2, N):
    strat1_wins = 0
    strat2_wins = 0

    for i in range(N):
        winner = game(strat1, strat2)
        if winner == "A":
            strat1_wins += 1
        else:
            strat2_wins += 1

    return (strat1_wins, strat2_wins)

# Match between conservative and random_strat 1000 times
(a,b) = run_match(conservative, random_strat, 1000)
print(f"Conservative wins: {a}")
print(f"Random wins: {b}")

# Match between conservative and coin_flip 1000 times
(a,b) = run_match(conservative, coin_flip, 1000)
print(f"Conservative wins: {a}")
print(f"Coin flip wins: {b}")