# Experiment 11: Loader / Linker - Program Block Table
#
# Given an ASM file with USE directives,
# identify all PROGRAM BLOCKS and generate a BLOCK TABLE
#
# BLOCK TABLE contains:
#   Block Name | Block Number | Address | Length
#
# USE directive switches between blocks
# USE (no operand) returns to default (unnamed) block

# ---- HARDCODED ASM FILE ----
# Format: (label, opcode, operand)
# USE switches the current block
asm_program = [
    ("MAIN",   "START",  "0"),
    ("",       "USE",    ""),          # default block (unnamed)
    ("FIRST",  "STL",    "RETADR"),
    ("",       "LDA",    "LENGTH"),
    ("",       "USE",    "CDATA"),     # switch to CDATA block
    ("C1",     "BYTE",   "C'EOF'"),
    ("C2",     "BYTE",   "X'05'"),
    ("",       "USE",    "CBLKS"),     # switch to CBLKS block
    ("BUFFER", "RESB",   "4096"),
    ("BUFFEND","EQU",    "*"),
    ("",       "USE",    ""),          # back to default block
    ("LENGTH", "WORD",   "0"),
    ("RETADR", "RESW",   "1"),
    ("",       "END",    "FIRST"),
]

def get_size(opcode, operand):
    if opcode in ("START", "END", "EQU", "USE"):
        return 0
    if opcode == "WORD":
        return 3
    if opcode == "RESB":
        return int(operand)
    if opcode == "RESW":
        return 3 * int(operand)
    if opcode == "BYTE":
        # C'...' length = number of chars, X'...' length = half hex digits
        if operand.startswith("C'"):
            return len(operand) - 3   # subtract C''
        if operand.startswith("X'"):
            return (len(operand) - 3 + 1) // 2
    return 3

def build_block_table(asm_program):
    # blocks dict: block_name -> {'number': n, 'start': addr, 'locctr': current_addr}
    blocks   = {}
    block_order = []   # to preserve insertion order for display
    block_num   = 0

    current_block = ""  # default unnamed block

    # Initialize default block
    blocks[""] = {'number': block_num, 'start': 0, 'locctr': 0}
    block_order.append("")

    start_addr = 0

    for label, opcode, operand in asm_program:
        if opcode == "START":
            start_addr = int(operand)
            blocks[""]["start"]  = start_addr
            blocks[""]["locctr"] = start_addr
            continue

        if opcode == "END":
            continue

        if opcode == "USE":
            # Switch to named block (or back to default if operand empty)
            new_block = operand.strip()
            if new_block not in blocks:
                block_num += 1
                # New block starts after current max address (simplified: starts at 0, assembled separately)
                blocks[new_block] = {'number': block_num, 'start': 0, 'locctr': 0}
                block_order.append(new_block)
            current_block = new_block
            continue

        # Increment locctr of current block
        blocks[current_block]['locctr'] += get_size(opcode, operand)

    return blocks, block_order

blocks, block_order = build_block_table(asm_program)

print("=== Program Block Table ===")
print(f"  {'Block Name':<15} {'Block No':<12} {'Address':<12} {'Length'}")
print("  " + "-" * 50)
for name in block_order:
    b     = blocks[name]
    bname = name if name else "(default)"
    length = b['locctr'] - b['start'] if name == "" else b['locctr']
    print(f"  {bname:<15} {b['number']:<12} {b['start']:<12} {length}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded asm_program + last 9 lines)
# ============================================================

# asm_program = []
# n = int(input("Enter number of lines: "))
# for _ in range(n):
#     parts = input("label opcode operand (use '-' for empty): ").split()
#     label   = parts[0] if parts[0] != '-' else ''
#     opcode  = parts[1]
#     operand = parts[2] if len(parts) > 2 and parts[2] != '-' else ''
#     asm_program.append((label, opcode, operand))
#
# blocks, block_order = build_block_table(asm_program)
# print("\n=== Program Block Table ===")
# print(f"  {'Block Name':<15} {'Block No':<12} {'Address':<12} {'Length'}")
# print("  " + "-" * 50)
# for name in block_order:
#     b = blocks[name]
#     bname = name if name else "(default)"
#     length = b['locctr'] - b['start'] if name == "" else b['locctr']
#     print(f"  {bname:<15} {b['number']:<12} {b['start']:<12} {length}")

# ============================================================
# SAMPLE INPUT (hardcoded above):
#
# EXPECTED OUTPUT:
#   === Program Block Table ===
#     Block Name      Block No     Address      Length
#     --------------------------------------------------
#     (default)       0            0            9
#     CDATA           1            0            4
#     CBLKS           2            0            4099
# ============================================================
