# Experiment 8: Basic Block Identification from TAC (Three Address Code)
#
# A basic block is a maximal sequence of consecutive statements with:
#   - single entry point (first statement)
#   - single exit point (last statement)
#
# LEADER rules (a statement is a leader if):
#   1. It is the FIRST statement of the program
#   2. It is the TARGET of any jump (goto/if)
#   3. It is the statement IMMEDIATELY AFTER a jump

# ---- HARDCODED TAC ----
# Each statement is a string as you would write in TAC
tac = [
    "t1 = a + b",       # line 0 - leader (rule 1: first statement)
    "t2 = t1 * c",      # line 1
    "if t2 > 10 goto L1",  # line 2
    "t3 = t2 - d",      # line 3 - leader (rule 3: after jump)
    "goto L2",          # line 4
    "L1: t4 = t2 + d",  # line 5 - leader (rule 2: target of jump)
    "t5 = t4 * 2",      # line 6
    "L2: t6 = t5 + t3", # line 7 - leader (rule 2: target of jump)
    "return t6"         # line 8
]

def find_leaders(tac):
    leaders = set()
    leaders.add(0)  # Rule 1: first statement is always a leader

    for i, stmt in enumerate(tac):
        stmt = stmt.strip()

        # Rule 2: if this line is a label (e.g. "L1: ..."), it's a leader
        if ':' in stmt and not '=' in stmt.split(':')[0]:
            leaders.add(i)

        # Check for goto or if...goto
        if 'goto' in stmt:
            # Rule 3: statement right after a jump is a leader
            if i + 1 < len(tac):
                leaders.add(i + 1)

            # Rule 2: find the target label and mark it as leader
            target_label = stmt.split('goto')[-1].strip()
            for j, s in enumerate(tac):
                if s.strip().startswith(target_label + ':'):
                    leaders.add(j)

    return sorted(leaders)

def get_basic_blocks(tac, leaders):
    blocks = []
    for idx, leader in enumerate(leaders):
        # Block ends just before the next leader (or at end of tac)
        if idx + 1 < len(leaders):
            block = tac[leader: leaders[idx + 1]]
        else:
            block = tac[leader:]
        blocks.append((leader, block))
    return blocks

leaders = find_leaders(tac)
blocks  = get_basic_blocks(tac, leaders)

print("=== TAC Input ===")
for i, stmt in enumerate(tac):
    print(f"  {i}: {stmt}")

print(f"\nLeader line numbers: {leaders}")
print(f"Total basic blocks : {len(blocks)}\n")

print("=== Basic Blocks ===")
for block_num, (start, stmts) in enumerate(blocks):
    print(f"\nBlock {block_num + 1} (starts at line {start}):")
    for stmt in stmts:
        print(f"  {stmt}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded tac + last 14 lines)
# ============================================================

# tac = []
# n = int(input("Enter number of TAC statements: "))
# for i in range(n):
#     stmt = input(f"  Statement {i}: ")
#     tac.append(stmt)
#
# leaders = find_leaders(tac)
# blocks  = get_basic_blocks(tac, leaders)
# print(f"\nLeader line numbers: {leaders}")
# print(f"Total basic blocks : {len(blocks)}\n")
# print("=== Basic Blocks ===")
# for block_num, (start, stmts) in enumerate(blocks):
#     print(f"\nBlock {block_num + 1} (starts at line {start}):")
#     for stmt in stmts:
#         print(f"  {stmt}")

# ============================================================
# SAMPLE INPUT (hardcoded tac above):
#     0: t1 = a + b
#     1: t2 = t1 * c
#     2: if t2 > 10 goto L1
#     3: t3 = t2 - d
#     4: goto L2
#     5: L1: t4 = t2 + d
#     6: t5 = t4 * 2
#     7: L2: t6 = t5 + t3
#     8: return t6
#
# EXPECTED OUTPUT:
#     Leader line numbers: [0, 3, 5, 7]
#     Total basic blocks : 4
#
#     Block 1 (starts at line 0):
#       t1 = a + b
#       t2 = t1 * c
#       if t2 > 10 goto L1
#
#     Block 2 (starts at line 3):
#       t3 = t2 - d
#       goto L2
#
#     Block 3 (starts at line 5):
#       L1: t4 = t2 + d
#       t5 = t4 * 2
#
#     Block 4 (starts at line 7):
#       L2: t6 = t5 + t3
#       return t6
# ============================================================
