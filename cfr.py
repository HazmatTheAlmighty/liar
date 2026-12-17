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

test_node = {"regret_sum": [3, -1, 1], "strategy_sum": [0.0, 0.0, 0.0], "actions": [11, 12, 13]}
print(get_strategy(test_node))