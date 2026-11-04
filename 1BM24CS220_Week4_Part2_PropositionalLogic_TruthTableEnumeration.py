
from itertools import product

def entails(query):
    symbols = ["P", "Q", "R"]

    for values in product([False, True], repeat=3):
        model = dict(zip(symbols, values))

        P = model["P"]
        Q = model["Q"]
        R = model["R"]

        # Knowledge base
        sentence1 = (not Q) or P       # Q -> P
        sentence2 = (not P) or (not Q) # P -> not Q
        sentence3 = Q or R             # Q OR R

        KB = sentence1 and sentence2 and sentence3

        # Only check the query when KB is true
        if KB and not query(P, Q, R):
            return False

    return True


print("KB entails R:", entails(lambda P, Q, R: R))

print("KB entails R -> P:",
      entails(lambda P, Q, R: (not R) or P))

print("KB entails Q -> R:",
      entails(lambda P, Q, R: (not Q) or R))
