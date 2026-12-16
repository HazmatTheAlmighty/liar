import random

def random_strat(die, history, legal_moves):
    move = random.randint(0, len(legal_moves))
    made = legal_moves[move]

    return made

def conservative(die, history, legal_moves):
    possible_moves = [die, legal_moves[-1]]
    for move in possible_moves:
        if history[-1] < move:
            return move
