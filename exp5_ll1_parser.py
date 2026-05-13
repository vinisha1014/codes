# Experiment 5: LL(1) Parser Simulation
#
# Given a grammar and a parsing table,
# simulate the stack-based LL(1) parse to ACCEPT or REJECT a string
#
# Algorithm:
#   1. Push $ and Start symbol onto stack
#   2. Read input token by token
#   3. If top of stack == current token: match and advance
#   4. If top of stack is non-terminal: look up table[top][token], push production in reverse
#   5. If top == $ and token == $: ACCEPT
#   6. Otherwise: REJECT

# ---- HARDCODED GRAMMAR ----
# Grammar (after left recursion removal):
#   E  -> T E'
#   E' -> + T E' | ε
#   T  -> F T'
#   T' -> * F T' | ε
#   F  -> ( E ) | id

# LL(1) Parsing Table
# table[NonTerminal][terminal] = production (as list of symbols)
# "ε" means pop without pushing anything (epsilon production)

parsing_table = {
    "E":  { "id": ["T", "E'"],  "(": ["T", "E'"] },
    "E'": { "+":  ["+", "T", "E'"],  ")": ["ε"],  "$": ["ε"] },
    "T":  { "id": ["F", "T'"],  "(": ["F", "T'"] },
    "T'": { "+":  ["ε"],  "*": ["*", "F", "T'"],  ")": ["ε"],  "$": ["ε"] },
    "F":  { "id": ["id"],  "(": ["(", "E", ")"] }
}

# Non-terminals in this grammar
non_terminals = set(parsing_table.keys())

def ll1_parse(input_string, start_symbol="E"):
    # Tokenize input: split by space, append $ as end marker
    tokens = input_string.strip().split() + ["$"]

    # Stack starts with $ at bottom, start symbol on top
    stack = ["$", start_symbol]

    print(f"\nParsing: {' '.join(tokens)}")
    print(f"{'Stack':<40} {'Input':<30} {'Action'}")
    print("-" * 85)

    idx = 0  # current position in token list

    while stack:
        top = stack[-1]
        current = tokens[idx]

        stack_str = " ".join(reversed(stack))
        input_str = " ".join(tokens[idx:])

        if top == "$" and current == "$":
            print(f"{stack_str:<40} {input_str:<30} ACCEPT")
            print("\nResult: STRING ACCEPTED")
            return

        elif top == current:
            # Top of stack matches current token: match and pop
            print(f"{stack_str:<40} {input_str:<30} Match '{top}'")
            stack.pop()
            idx += 1

        elif top in non_terminals:
            # Look up parsing table
            if current in parsing_table.get(top, {}):
                production = parsing_table[top][current]
                print(f"{stack_str:<40} {input_str:<30} {top} -> {' '.join(production)}")
                stack.pop()
                # Push production in reverse so leftmost symbol is on top
                if production != ["ε"]:
                    for symbol in reversed(production):
                        stack.append(symbol)
            else:
                print(f"{stack_str:<40} {input_str:<30} ERROR: no rule for {top} with '{current}'")
                print("\nResult: STRING REJECTED")
                return
        else:
            print(f"{stack_str:<40} {input_str:<30} ERROR: mismatch '{top}' vs '{current}'")
            print("\nResult: STRING REJECTED")
            return

    print("\nResult: STRING REJECTED")

# ---- HARDCODED TEST ----
ll1_parse("id + id * id")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment ll1_parse("id + id * id") above)
# ============================================================

# input_string = input("Enter input string (tokens space-separated, e.g. 'id + id * id'): ")
# ll1_parse(input_string)

# ============================================================
# SAMPLE INPUT:
#     id + id * id
#
# EXPECTED OUTPUT:
#     Parsing: id + id * id $
#     Stack                                    Input                          Action
#     -------------------------------------------------------------------------------------
#     $ E                                      id + id * id $                 E -> T E'
#     $ E' T                                   id + id * id $                 T -> F T'
#     $ E' T' F                                id + id * id $                 F -> id
#     $ E' T' id                               id + id * id $                 Match 'id'
#     $ E' T'                                  + id * id $                    T' -> ε
#     $ E'                                     + id * id $                    E' -> + T E'
#     $ E' T +                                 + id * id $                    Match '+'
#     $ E' T                                   id * id $                      T -> F T'
#     ...
#     $                                        $                              ACCEPT
#
#     Result: STRING ACCEPTED
# ============================================================
