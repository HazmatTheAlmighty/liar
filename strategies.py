import random

# Chooses a random legal strategy from the list of legal moves including calling liar randomly
def random_strat(die, history, legal_moves):
    return random.choice(legal_moves)

# Only calls what it can see (i.e. if it has a 3, it will only call 1 3, and if it's already called 1 3, it will call liar)
def conservative(die, history, legal_moves):
    possible_moves = [die, legal_moves[-1]]
    for move in possible_moves:
        if history[-1] < move:
            return move

# 50% of the time, calls liar. The other 50% of time, calls a random move that isn't liar and is legal.
def coin_flip(die, history, legal_moves):
    if random.randint(0,1) == 0:
        return 13
    else:
        move = random_strat(die, history, legal_moves)
        while (move == 13):
            move = random_strat(die, history, legal_moves)
        return move
