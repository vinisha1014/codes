# Experiment 12: Loader / Linker - D Record, R Record, Local Symbol Table
#
# Given an ASM file with EXTDEF and EXTREF directives, generate:
#   1. D Record : defines symbols exported by this module (EXTDEF)
#                 Format: D^symname^address^symname^address...
#   2. R Record : references symbols from other modules (EXTREF)
#                 Format: R^symname^symname...
#   3. Local Symbol Table: name -> address (only for labels defined HERE)
#
# Assumption: all instructions are 3 bytes
# EXTDEF = symbols defined here, usable by other modules
# EXTREF = symbols defined elsewhere, used here

# ---- HARDCODED ASM PROGRAM (from guidelines example) ----
# Format: (label, opcode, operand)
asm_program = [
    ("PG1",  "START",  "0000"),
    ("",     "EXTDEF", "A,B"),        # A and B are defined here, exported
    ("",     "EXTREF", "C,D"),        # C and D are defined elsewhere
    ("",     "ADD",    "ABC"),
    ("A",    "SUB",    "PQR"),        # label A is at this address
    ("",     "ADD",    "ABC1"),
    ("B",    "MUL",    "ABC"),        # label B is at this address
    ("",     "END",    ""),
]

def generate_records(asm_program):
    symbol_table = {}   # label -> address (hex string)
    extdef_syms  = []   # symbols to go in D record
    extref_syms  = []   # symbols to go in R record

    locctr = 0
    start_addr = 0

    # ---- Pass 1: build symbol table with addresses ----
    for label, opcode, operand in asm_program:

        if opcode == "START":
            locctr     = int(operand, 16) if operand else 0
            start_addr = locctr
            # Program name label goes in symbol table too
            if label:
                symbol_table[label] = format(locctr, '06X')
            continue

        if opcode == "EXTDEF":
            # Just record which symbols are exported (addresses found later)
            extdef_syms = [s.strip() for s in operand.split(',')]
            continue

        if opcode == "EXTREF":
            # Record which symbols are imported
            extref_syms = [s.strip() for s in operand.split(',')]
            continue

        if opcode == "END":
            continue

        # Record label address before advancing locctr
        if label:
            symbol_table[label] = format(locctr, '06X')

        locctr += 3  # all instructions are 3 bytes (as per guidelines)

    # ---- Generate D Record ----
    # D^sym^addr^sym^addr...
    d_parts = []
    for sym in extdef_syms:
        addr = symbol_table.get(sym, "??????")
        d_parts.append(f"{sym}^{addr}")
    d_record = "D^" + "^".join(d_parts)

    # ---- Generate R Record ----
    # R^sym^sym...
    r_record = "R^" + "^".join(extref_syms) + "^"

    # ---- Local Symbol Table (only labels defined in this file) ----
    # Exclude program name (START label), keep only actual code labels
    local_syms = {k: v for k, v in symbol_table.items()
                  if k not in extref_syms}

    return d_record, r_record, local_syms

d_record, r_record, local_syms = generate_records(asm_program)

print("=== D Record ===")
print(f"  {d_record}")

print("\n=== R Record ===")
print(f"  {r_record}")

print("\n=== Local Symbol Table ===")
print(f"  {'Symbol NAME':<15} {'value'}")
print("  " + "-" * 25)
for sym, addr in local_syms.items():
    print(f"  {sym:<15} {addr}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded asm_program + last 13 lines)
# ============================================================

# asm_program = []
# n = int(input("Enter number of lines: "))
# for _ in range(n):
#     parts = input("label opcode operand (use '-' for empty field): ").split()
#     label   = parts[0] if parts[0] != '-' else ''
#     opcode  = parts[1]
#     operand = ' '.join(parts[2:]) if len(parts) > 2 else ''
#     asm_program.append((label, opcode, operand))
#
# d_record, r_record, local_syms = generate_records(asm_program)
# print("\n=== D Record ===")
# print(f"  {d_record}")
# print("\n=== R Record ===")
# print(f"  {r_record}")
# print("\n=== Local Symbol Table ===")
# print(f"  {'Symbol NAME':<15} {'value'}")
# print("  " + "-" * 25)
# for sym, addr in local_syms.items():
#     print(f"  {sym:<15} {addr}")

# ============================================================
# SAMPLE INPUT (from guidelines):
#   PG1  START  0000
#        EXTDEF A, B
#        EXTREF C, D
#        ADD    ABC
#   A    SUB    PQR
#        ADD    ABC1
#   B    MUL    ABC
#        END
#
# EXPECTED OUTPUT:
#   === D Record ===
#     D^A^000003^B^000009
#
#   === R Record ===
#     R^C^D^
#
#   === Local Symbol Table ===
#     Symbol NAME     value
#     -------------------------
#     PG1             000000
#     A               000003
#     B               000009
# ============================================================
