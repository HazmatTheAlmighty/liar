
import random
from strategies import conservative, random_strat

def find_move(rank):
    quant = ((rank - 1)//6) + 1
    face = ((rank - 1)%6) + 1

    return (quant, face)

def get_legal(history):
    ALL_BIDS = [1,2,3,4,5,6,7,8,9,10,11,12,13]
    last = history[-1] if history else 0
    legal = [b for b in ALL_BIDS if b > last]
    if last > 0:          
        legal.append(13)
    return legal

def game(strat1, strat2):
    #roll die
    dice = {"A": random.randint(1,6), "B": random.randint(1,6)}
    strats = {"A": strat1, "B": strat2}

    bid = 0
    turn = "A"

    history = ()

    while(True):
        legal = get_legal(history)
        move = strats[turn](dice[turn], history, legal)
        history.append(move)

        if move == 13:    
            final_move = find_move(history[-2])
                
            q = final_move[0]
            f = final_move[1]

            if ((q == 1) and ((dice["A"] == f) or (dice["B"] == f))) or ((q == 2) and ((dice["A"] == f) and (dice["B"] == f))):
                winner = turn
                break
            else:
                winner = turn
                break

        if turn == "A":
            turn = "B"
        else:
            turn = "A"

    return winner