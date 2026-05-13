# Experiment 3: Remove Left Recursion from a Grammar
#
# Left recursion: A -> A alpha | beta
# After removal:  A -> beta A'
#                 A' -> alpha A' | epsilon
#
# This code handles DIRECT left recursion only
# (which is what is asked in lab exams)

# ---- HARDCODED GRAMMAR ----
# Format: each rule is (LHS, [list of productions])
# Each production is a string like "Aa" or "b"
#
# Example grammar:
#   E -> E + T | T
#   T -> T * F | F
#   F -> ( E ) | id

grammar = {
    'E': ['E+T', 'T'],
    'T': ['T*F', 'F'],
    'F': ['(E)', 'id']
}

def remove_left_recursion(grammar):
    new_grammar = {}

    for nt, productions in grammar.items():
        # Separate productions into:
        # alpha_list: productions that START with the non-terminal (left recursive)
        # beta_list:  productions that DON'T start with the non-terminal
        alpha_list = []
        beta_list  = []

        for prod in productions:
            if prod.startswith(nt):
                # Left recursive: A -> A alpha, collect alpha part
                alpha_list.append(prod[len(nt):])
            else:
                beta_list.append(prod)

        if not alpha_list:
            # No left recursion for this non-terminal, keep as is
            new_grammar[nt] = productions
        else:
            # Apply the transformation
            # A  -> beta A'   (for each beta)
            # A' -> alpha A' | epsilon
            new_nt = nt + "'"   # e.g. E becomes E'

            # New A rules: beta A' for each beta
            new_grammar[nt] = [b + new_nt for b in beta_list]

            # New A' rules: alpha A' for each alpha, plus epsilon
            new_grammar[new_nt] = [a + new_nt for a in alpha_list] + ['ε']

    return new_grammar

print("=== Original Grammar ===")
for nt, prods in grammar.items():
    print(f"  {nt} -> {' | '.join(prods)}")

result = remove_left_recursion(grammar)

print("\n=== Grammar After Left Recursion Removal ===")
for nt, prods in result.items():
    print(f"  {nt} -> {' | '.join(prods)}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded grammar + last 6 lines)
# ============================================================

# grammar = {}
# n = int(input("Enter number of non-terminals: "))
# for _ in range(n):
#     nt = input("Enter non-terminal (e.g. E): ").strip()
#     prods = input(f"Enter productions for {nt} separated by | (e.g. E+T|T): ").strip().split('|')
#     grammar[nt] = [p.strip() for p in prods]
#
# print("\n=== Original Grammar ===")
# for nt, prods in grammar.items():
#     print(f"  {nt} -> {' | '.join(prods)}")
#
# result = remove_left_recursion(grammar)
# print("\n=== Grammar After Left Recursion Removal ===")
# for nt, prods in result.items():
#     print(f"  {nt} -> {' | '.join(prods)}")

# ============================================================
# SAMPLE INPUT:
#     E -> E+T | T
#     T -> T*F | F
#     F -> (E) | id
#
# EXPECTED OUTPUT:
#     === Original Grammar ===
#       E -> E+T | T
#       T -> T*F | F
#       F -> (E) | id
#
#     === Grammar After Left Recursion Removal ===
#       E  -> TE'
#       E' -> +TE' | ε
#       T  -> FT'
#       T' -> *FT' | ε
#       F  -> (E) | id
# ============================================================
