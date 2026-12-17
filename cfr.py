from game_functs import *
from training_functs import *
import pickle, time

# A "notebook" of information sets, with a page for every situation that can arise in the game. Each page contains the regret sum and strategy sum for each action available in that situation.
info_sets = {}

# Pull up the page for a given situation, creating it if it doesn't exist yet. A situation is defined by the player's die and the history of bids so far.
def get_node(die, history):
    key = (die, history)
    if key not in info_sets:
        actions = get_legal(history)
        n = len(actions)
        info_sets[key] = {"regret_sum": [0.0] * n, "strategy_sum": [0.0] * n, "actions": actions}

    return info_sets[key]

# Given a node, return the strategy to use at that node. The strategy is a probability distribution over the actions available at that node, calculated from the regret sum for each action.
def get_strategy(node):
    positives = [max(r, 0) for r in node["regret_sum"]]
    total_positive = sum(positives)
    if total_positive > 0:
        return [p / total_positive for p in positives]
        
    else:
        return [1.0 / len(node["actions"])] * len(node["actions"])

# Called only when last move in history is liar, returns result for the person who's bid got challenged. +1 if they win (i.e. told the truth), -1 if they lose (i.e. lied).
def payoff(dice, history):
    #Find the bid that got challenged
    bid = history[-2]
    q, f = find_move(bid)

    #Check if that bid was truthful or not
    count = (dice[0] == f) + (dice[1] == f)
    return +1 if count >= q else -1

def cfr(dice, history, reach_A, reach_B):
    # Checks if game is over by checking if the last move was liar, return the payoff for the player whose bid got challenged 
    if history and history[-1] == 13:
        return payoff(dice, history)

    # Figure out who's turn it is. If 0, history is even so it's A's turn. If 1, history is odd so it's B's turn. 
    # Then, open the notebook to this situation or make a new one. Only pass die of the player whose turn it is.
    # Get the strategy from the node
    player = len(history) % 2
    node = get_node(dice[player], history)
    strategy = get_strategy(node)
    actions = node["actions"]

    # Try every possible move. For each action, build a history as it would be after playing it (i.e., forecast a game afterwards)
    values = [0] * len(actions)
    for i, a in enumerate(actions):
        next_history = history + (a,)

        # Recursively call cfr to work out the rest of the game given a certain move made at this node.
        # Negates cfr's payoff since payoff gives the result of the opponent's perspective thru alternation
        # Only the mover's reach is updated since it's the only one who's choice affects where the game goes from here
        if player == 0:
            values[i] = -cfr(dice, next_history, reach_A * strategy[i], reach_B)
        else:
            values[i] = -cfr(dice, next_history, reach_A, reach_B * strategy[i])

    # Probability weighted expected value of this node given the player who's turn it is
    node_value = sum(strategy[i] * values[i] for i in range(len(actions)))

    # Sort reach probabilities into the player vs opponent perspectives
    my_reach = reach_A if player == 0 else reach_B
    opp_reach = reach_B if player == 0 else reach_A

    # Update regret, figuring out how much better a certain move is than the average move at this node.
    # Multiplied by the reach of the opponent, because this specific situation only matters as much as the opponent's reach allows it to happen.
    # Add to the record of what's actually been played, weighed by my reach since if it's something I don't often play, it shouldn't matter
    for i in range(len(actions)):
        node["regret_sum"][i] += opp_reach * (values[i] - node_value)
        node["strategy_sum"][i] += my_reach * strategy[i]

    return node_value

# Run a training session for N iterations, where each iteration is 36 different combinations of die on the table, all condensing into the info_set
def training(iterations, every=100):
    # Set up timing and benchmarking
    start_time = time.time()
    value_total = 0
    prev = None

    #Iterate iterations times, each time learning from the regret of the past iteration
    for t in range(1, iterations + 1):
        total = 0
        for die_A in range(1, 7):
            for die_B in range(1, 7):
                # Play out every possible game of this combination from start to finish
                total += cfr((die_A, die_B), (), 1, 1)
        value_total += total / 36

        # Once per 100 iterations (per checkpoint)
        if t % every == 0:
            # Log the time, then find the current strategy across all situations
            # Compare it to the previous snapshot to see how much it's changed since the last checkpoint
            mins = (time.time() - start_time) / 60
            snap = snapshot(info_sets)
            delta = max_change(prev, snap) if prev else float("nan")

            # Print summary line to the screen and log file
            log(f"Iter {t} | {mins:.1f} min | value(A) = {value_total / t:+.3f} | max Δ = {delta:.3f}")
            for name, key in PROBES.items():
                log(f"  {name}: {top_moves(info_sets, key)}")

            # After printing probe situations, save a checkpoint file
            with open(f"info_sets_{t}.pkl", "wb") as f:
                pickle.dump(info_sets, f)

            # Save current snap to be previous snap
            prev = snap



training(200, every = 10)

with open("info_sets.pkl", "wb") as f:
    pickle.dump(info_sets, f)

print(len(info_sets))