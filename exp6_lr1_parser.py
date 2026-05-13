# Experiment 6: LR(1) Parser Simulation
#
# Given an LR(1) action/goto table, simulate stack-based parsing
# to ACCEPT or REJECT a string
#
# Algorithm:
#   1. Stack holds states. Start with state 0.
#   2. For each token, check action[current_state][token]:
#       - shift N  : push token and new state N
#       - reduce A -> alpha : pop |alpha| states, push goto[top_state][A]
#       - accept   : ACCEPT
#       - error    : REJECT

# ---- HARDCODED GRAMMAR ----
# Grammar:
#   (0) S' -> E
#   (1) E  -> E + T
#   (2) E  -> T
#   (3) T  -> T * F
#   (4) T  -> F
#   (5) F  -> ( E )
#   (6) F  -> id

# Productions: used during reduce to know how many symbols to pop and what LHS is
# Format: (LHS, length_of_RHS)
productions = {
    0: ("S'", 1),  # S' -> E
    1: ("E",  3),  # E  -> E + T
    2: ("E",  1),  # E  -> T
    3: ("T",  3),  # T  -> T * F
    4: ("T",  1),  # T  -> F
    5: ("F",  3),  # F  -> ( E )
    6: ("F",  1),  # F  -> id
}

# Action table: action[state][terminal] = ('shift', state) | ('reduce', prod_num) | ('accept',)
action = {
    0:  { 'id': ('shift',5),  '(': ('shift',4) },
    1:  { '+':  ('shift',6),  '$': ('accept',) },
    2:  { '+':  ('reduce',2), '*': ('shift',7),  ')': ('reduce',2), '$': ('reduce',2) },
    3:  { '+':  ('reduce',4), '*': ('reduce',4), ')': ('reduce',4), '$': ('reduce',4) },
    4:  { 'id': ('shift',5),  '(': ('shift',4) },
    5:  { '+':  ('reduce',6), '*': ('reduce',6), ')': ('reduce',6), '$': ('reduce',6) },
    6:  { 'id': ('shift',5),  '(': ('shift',4) },
    7:  { 'id': ('shift',5),  '(': ('shift',4) },
    8:  { '+':  ('shift',6),  ')': ('shift',11) },
    9:  { '+':  ('reduce',1), '*': ('shift',7),  ')': ('reduce',1), '$': ('reduce',1) },
    10: { '+':  ('reduce',3), '*': ('reduce',3), ')': ('reduce',3), '$': ('reduce',3) },
    11: { '+':  ('reduce',5), '*': ('reduce',5), ')': ('reduce',5), '$': ('reduce',5) },
}

# Goto table: goto[state][non_terminal] = new_state
goto = {
    0: { 'E': 1, 'T': 2, 'F': 3 },
    4: { 'E': 8, 'T': 2, 'F': 3 },
    6: { 'T': 9, 'F': 3 },
    7: { 'F': 10 },
}

def lr1_parse(input_string):
    # Tokenize: split by space, add $ at end
    tokens = input_string.strip().split() + ['$']

    stack = [0]       # stack holds states
    idx   = 0         # current input position

    print(f"\nParsing: {' '.join(tokens)}")
    print(f"{'Stack':<30} {'Input':<25} {'Action'}")
    print("-" * 75)

    while True:
        state   = stack[-1]
        current = tokens[idx]

        stack_str = str(stack)
        input_str = " ".join(tokens[idx:])

        if current not in action.get(state, {}):
            print(f"{stack_str:<30} {input_str:<25} ERROR: no action for state {state}, token '{current}'")
            print("\nResult: STRING REJECTED")
            return

        act = action[state][current]

        if act[0] == 'shift':
            # Push new state onto stack, advance input
            print(f"{stack_str:<30} {input_str:<25} Shift {act[1]}")
            stack.append(act[1])
            idx += 1

        elif act[0] == 'reduce':
            prod_num = act[1]
            lhs, rhs_len = productions[prod_num]
            # Pop rhs_len states off the stack
            for _ in range(rhs_len):
                stack.pop()
            # Find goto for exposed state and LHS
            top = stack[-1]
            print(f"{stack_str:<30} {input_str:<25} Reduce by production {prod_num} ({lhs})")
            if lhs not in goto.get(top, {}):
                print(f"ERROR: no goto for state {top}, non-terminal '{lhs}'")
                print("\nResult: STRING REJECTED")
                return
            stack.append(goto[top][lhs])

        elif act[0] == 'accept':
            print(f"{stack_str:<30} {input_str:<25} ACCEPT")
            print("\nResult: STRING ACCEPTED")
            return

# ---- HARDCODED TEST ----
lr1_parse("id + id * id")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment lr1_parse line above)
# ============================================================

# input_string = input("Enter input string (space-separated tokens, e.g. 'id + id * id'): ")
# lr1_parse(input_string)

# ============================================================
# SAMPLE INPUT:
#     id + id * id
#
# EXPECTED OUTPUT:
#     Parsing: id + id * id $
#     Stack                          Input                     Action
#     ---------------------------------------------------------------------------
#     [0]                            id + id * id $            Shift 5
#     [0, 5]                         + id * id $               Reduce by production 6 (F)
#     [0, 3]                         + id * id $               Reduce by production 4 (T)
#     [0, 2]                         + id * id $               Reduce by production 2 (E)
#     [0, 1]                         + id * id $               Shift 6
#     ...
#     [0, 1]                         $                         ACCEPT
#
#     Result: STRING ACCEPTED
# ============================================================
