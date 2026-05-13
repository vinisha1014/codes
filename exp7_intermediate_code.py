# Experiment 7: Intermediate Code Generation
#
# Step 1: Convert infix expression to postfix (using operator precedence stack)
# Step 2: Generate Quadruples and Triples from postfix
#
# Quadruples: (op, arg1, arg2, result)  - result stored in temp variable
# Triples:    (op, arg1, arg2)          - result referred by index number, no temp var

# Operator precedence for infix -> postfix conversion
PRECEDENCE = {'+': 1, '-': 1, '*': 2, '/': 2}

def infix_to_postfix(expr):
    # Shunting-yard algorithm
    output  = []   # output postfix list
    op_stack = []  # operator stack

    # Tokenize: split expression into operands and operators
    tokens = []
    i = 0
    while i < len(expr):
        if expr[i].isspace():
            i += 1
            continue
        if expr[i].isalnum():
            # Collect full multi-char operand like 'a1' or 'abc'
            j = i
            while j < len(expr) and expr[j].isalnum():
                j += 1
            tokens.append(expr[i:j])
            i = j
        else:
            tokens.append(expr[i])
            i += 1

    for token in tokens:
        if token == '(':
            op_stack.append(token)

        elif token == ')':
            # Pop until matching (
            while op_stack and op_stack[-1] != '(':
                output.append(op_stack.pop())
            op_stack.pop()  # remove the (

        elif token in PRECEDENCE:
            # Pop higher or equal precedence operators first
            while (op_stack and op_stack[-1] != '(' and
                   op_stack[-1] in PRECEDENCE and
                   PRECEDENCE[op_stack[-1]] >= PRECEDENCE[token]):
                output.append(op_stack.pop())
            op_stack.append(token)

        else:
            # Operand: directly to output
            output.append(token)

    # Pop remaining operators
    while op_stack:
        output.append(op_stack.pop())

    return output

def generate_quads_triples(postfix):
    stack = []       # operand stack
    quads = []       # list of (op, arg1, arg2, result)
    trips = []       # list of (op, arg1, arg2)
    temp_count = 1   # counter for temp variables t1, t2, ...

    for token in postfix:
        if token in PRECEDENCE:
            # Pop two operands
            arg2 = stack.pop()
            arg1 = stack.pop()
            result = f"t{temp_count}"
            temp_count += 1

            # For triples: arg can be an index reference like (0) if it came from a previous triple
            quads.append((token, arg1, arg2, result))
            trips.append((token, arg1, arg2))

            # Push result for quads, push triple index for triples
            stack.append(result)
        else:
            stack.append(token)

    return quads, trips

# ---- HARDCODED INPUT ----
infix_expr = "a + b * c - d"

postfix = infix_to_postfix(infix_expr)
print(f"Infix Expression  : {infix_expr}")
print(f"Postfix Expression: {' '.join(postfix)}")

quads, trips = generate_quads_triples(postfix)

print("\n--- Quadruples ---")
print(f"{'Index':<8} {'Op':<6} {'Arg1':<8} {'Arg2':<8} {'Result'}")
print("-" * 40)
for i, (op, a1, a2, res) in enumerate(quads):
    print(f"{i:<8} {op:<6} {a1:<8} {a2:<8} {res}")

print("\n--- Triples ---")
print(f"{'Index':<8} {'Op':<6} {'Arg1':<8} {'Arg2'}")
print("-" * 35)
for i, (op, a1, a2) in enumerate(trips):
    # In triples, if arg was result of prev triple, show as (index)
    a1_disp = a1 if not a1.startswith('t') else f"({int(a1[1:]) - 1})"
    a2_disp = a2 if not a2.startswith('t') else f"({int(a2[1:]) - 1})"
    print(f"{i:<8} {op:<6} {a1_disp:<8} {a2_disp}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded line + last 18 lines)
# ============================================================

# infix_expr = input("Enter infix expression (e.g. a + b * c - d): ")
# postfix = infix_to_postfix(infix_expr)
# print(f"Postfix: {' '.join(postfix)}")
# quads, trips = generate_quads_triples(postfix)
# print("\n--- Quadruples ---")
# print(f"{'Index':<8} {'Op':<6} {'Arg1':<8} {'Arg2':<8} {'Result'}")
# print("-" * 40)
# for i, (op, a1, a2, res) in enumerate(quads):
#     print(f"{i:<8} {op:<6} {a1:<8} {a2:<8} {res}")
# print("\n--- Triples ---")
# print(f"{'Index':<8} {'Op':<6} {'Arg1':<8} {'Arg2'}")
# print("-" * 35)
# for i, (op, a1, a2) in enumerate(trips):
#     a1_disp = a1 if not a1.startswith('t') else f"({int(a1[1:]) - 1})"
#     a2_disp = a2 if not a2.startswith('t') else f"({int(a2[1:]) - 1})"
#     print(f"{i:<8} {op:<6} {a1_disp:<8} {a2_disp}")

# ============================================================
# SAMPLE INPUT:
#     a + b * c - d
#
# EXPECTED OUTPUT:
#     Infix Expression  : a + b * c - d
#     Postfix Expression: a b c * + d -
#
#     --- Quadruples ---
#     Index    Op     Arg1     Arg2     Result
#     ----------------------------------------
#     0        *      b        c        t1
#     1        +      a        t1       t2
#     2        -      t2       d        t3
#
#     --- Triples ---
#     Index    Op     Arg1     Arg2
#     -----------------------------------
#     0        *      b        c
#     1        +      a        (0)
#     2        -      (1)      d
# ============================================================
