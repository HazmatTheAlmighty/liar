from game_functs import *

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

def payoff(dice, history):
    bid = history[-2]
    q, f = find_move(bid)
    count = (dice[0] == f) + (dice[1] == f)
    return +1 if count >= q else -1


LIAR = 13

tests = [
    # (dice,    history,           expected)
    ((3, 5),    (5, LIAR),         1),   # one 5: true
    ((3, 4),    (5, LIAR),        -1),   # one 5: no 5s
    ((5, 5),    (11, LIAR),        1),   # two 5s: both are 5s
    ((5, 2),    (2, 11, LIAR),    -1),   # two 5s: only one 5
    ((4, 4),    (9, LIAR),        -1),   # two 3s: fours don't count
]

for dice, history, expected in tests:
    result = payoff(dice, history)
    status = "PASS" if result == expected else "FAIL"
    print(f"{status}: dice={dice} history={history} expected {expected}, got {result}")
