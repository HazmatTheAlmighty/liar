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

legal_moves = [1,2,3,4,5,6,7,8,9,10,11,12,13]

def legalize(legal_moves,history):
    return legal_moves[legal_moves.index(history[-1])+1:]

def find_move(rank):
    quant = ((rank - 1)//6) + 1
    face = ((rank - 1)%6) + 1

    return (quant, face)

winner = ""

def game():
    #roll die
    diceA = random.randint(1,6)
    print(f"A rolled: {diceA}")
    diceB = random.randint(1,6)
    print(f"B rolled: {diceB}")
    history = [0]

    bid = 0
    turn = "A"

    while(True):
        if turn == "A":
            move = conservative(diceA, history, legal_moves)
            history.append(move)
            
            if move == legal_moves[-1]:
                print("A bids: Liar!")
                final_move = find_move(history[-2])
                print(final_move)
                q = final_move[0]
                f = final_move[1]
                print(f"{q} {f}s")
                if ((q == 1) and ((diceA == f) or (diceB == f))) or ((q == 2) and ((diceA == f) and (diceB == f))):
                    winner = "B"
                    break
                else:
                    winner = "A"
                    break

            p_move = find_move(history[-1])
            print(f"A bids that there are at least {p_move[0]} {p_move[1]}s on the table")
            turn = "B"

        if turn == "B":
            move = random_strat(diceB, history, legal_moves)
            history.append(move)

            if move == legal_moves[-1]:
                print("B bids: Liar!")
                final_move = find_move(history[-2])
                q = final_move[0]
                f = final_move[1]
                if ((q == 1) and ((diceA == f) or (diceB == f))) or ((q == 2) and ((diceA == f) and(diceB == f))):
                    winner = "A"
                    break
                else:
                    winner = "B"
                    break

            p_move = find_move(history[-1])
            print(f"B bids that there are at least {p_move[0]} {p_move[1]}s on the table")
            turn = "A"

    return winner

winner = game()
print(f"{winner} wins!")







