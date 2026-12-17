import pickle
from game_functs import find_move

# LOG File for training runs to see if it converges to a good strategy early, skipping the need for 6 hour runs
LOG = open("training_log.txt", "a")

# Print and write to LOG file
def log(msg):
    print(msg)
    LOG.write(msg + "\n")
    LOG.flush()          

# Looking for specific situations to probe strategy for and print out the top 3 moves for each situation
PROBES = {
    "A opens w/1":  (1, ()),
    "A opens w/6":  (6, ()),
    "B 2 vs one 6": (2, (6,)),
    "B 5 vs one 5": (5, (5,)),
}

# Turn rank into a human-readable string, e.g. 1 -> "one 1", 7 -> "two 1s", 13 -> "LIAR"
def describe(rank):
    if rank == 13:
        return "LIAR"
    q, f = find_move(rank)
    return f"one {f}" if q == 1 else f"two {f}s"

# Get the most likely (best) moves for a given situation
def top_moves(info_sets, key, k=3):
    node = info_sets[key]
    probs = get_average_strategy(node)
    pairs = sorted(zip(node["actions"], probs), key=lambda x: -x[1])[:k]
    return ", ".join(f"{describe(a)} {p:.2f}" for a, p in pairs)

#Takes a photo of the strategy right now
def snapshot(info_sets):
    return {key: get_average_strategy(node) for key, node in info_sets.items()}

# Compare two snapshots and finds the single biggest change in strategy between them. Should return smaller and smaller changes as the training converges
def max_change(old, new):
    return max(abs(a - b)
               for key in new
               for a, b in zip(new[key], old[key]))

# Answer, CFR produces: normalize strategy_sum to get the average strategy for each situation
def get_average_strategy(node):
    total = sum(node["strategy_sum"])
    if total > 0:
        return [s / total for s in node["strategy_sum"]]
    else:
        return [1.0 / len(node["actions"])] * len(node["actions"])
