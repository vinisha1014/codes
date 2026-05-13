# Experiment 4: Compute FIRST() sets for a given grammar
#
# FIRST(A) = set of terminals that can appear as the first symbol
#            of any string derived from A
#
# Rules:
#   1. If X is terminal, FIRST(X) = {X}
#   2. If X -> epsilon, add epsilon to FIRST(X)
#   3. If X -> Y1 Y2 ... Yk:
#       - add FIRST(Y1) - {epsilon} to FIRST(X)
#       - if epsilon in FIRST(Y1), add FIRST(Y2) - {epsilon}, and so on
#       - if epsilon in FIRST(all Yi), add epsilon to FIRST(X)

# ---- HARDCODED GRAMMAR ----
# Format: dict of non-terminal -> list of productions (each production is a list of symbols)
#
# Grammar:
#   E  -> T E'
#   E' -> + T E' | ε
#   T  -> F T'
#   T' -> * F T' | ε
#   F  -> ( E ) | id

grammar = {
    "E":  [["T", "E'"]],
    "E'": [["+", "T", "E'"], ["ε"]],
    "T":  [["F", "T'"]],
    "T'": [["*", "F", "T'"], ["ε"]],
    "F":  [["(", "E", ")"], ["id"]]
}

# All non-terminals in this grammar
non_terminals = set(grammar.keys())

def compute_first(grammar):
    # Initialize FIRST set as empty for all non-terminals
    first = {nt: set() for nt in grammar}

    # Keep iterating until no more changes happen
    changed = True
    while changed:
        changed = False

        for nt, productions in grammar.items():
            for production in productions:

                # If production is epsilon directly
                if production == ["ε"]:
                    if "ε" not in first[nt]:
                        first[nt].add("ε")
                        changed = True
                    continue

                # Go through each symbol in the production
                for symbol in production:
                    if symbol not in non_terminals:
                        # Symbol is a terminal: add it and stop
                        if symbol not in first[nt]:
                            first[nt].add(symbol)
                            changed = True
                        break
                    else:
                        # Symbol is a non-terminal: add its FIRST minus epsilon
                        before = len(first[nt])
                        first[nt] |= (first[symbol] - {"ε"})
                        if len(first[nt]) != before:
                            changed = True

                        # If epsilon not in FIRST(symbol), stop here
                        if "ε" not in first[symbol]:
                            break
                else:
                    # All symbols had epsilon in their FIRST: add epsilon
                    if "ε" not in first[nt]:
                        first[nt].add("ε")
                        changed = True

    return first

print("=== Grammar ===")
for nt, prods in grammar.items():
    formatted = " | ".join(" ".join(p) for p in prods)
    print(f"  {nt} -> {formatted}")

first_sets = compute_first(grammar)

print("\n=== FIRST Sets ===")
for nt, fset in first_sets.items():
    print(f"  FIRST({nt}) = {{ {', '.join(sorted(fset))} }}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded grammar + last 7 lines)
# ============================================================

# grammar = {}
# non_terminals = set()
# n = int(input("Enter number of non-terminals: "))
# for _ in range(n):
#     nt = input("Enter non-terminal: ").strip()
#     non_terminals.add(nt)
#     k = int(input(f"  How many productions for {nt}? "))
#     grammar[nt] = []
#     for _ in range(k):
#         prod = input(f"  Enter production (space separated symbols, use 'ε' for epsilon): ").strip().split()
#         grammar[nt].append(prod)
#
# print("\n=== Grammar ===")
# for nt, prods in grammar.items():
#     formatted = " | ".join(" ".join(p) for p in prods)
#     print(f"  {nt} -> {formatted}")
#
# first_sets = compute_first(grammar)
# print("\n=== FIRST Sets ===")
# for nt, fset in first_sets.items():
#     print(f"  FIRST({nt}) = {{ {', '.join(sorted(fset))} }}")

# ============================================================
# SAMPLE INPUT (hardcoded grammar above):
#   E  -> T E'
#   E' -> + T E' | ε
#   T  -> F T'
#   T' -> * F T' | ε
#   F  -> ( E ) | id
#
# EXPECTED OUTPUT:
#   === FIRST Sets ===
#     FIRST(E)  = { (, id }
#     FIRST(E') = { +, ε }
#     FIRST(T)  = { (, id }
#     FIRST(T') = { *, ε }
#     FIRST(F)  = { (, id }
# ============================================================
