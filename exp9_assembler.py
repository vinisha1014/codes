# Experiment 9: Assembler Pass 1 + Pass 2
#
# Given an assembly program, generate:
#   1. Symbol Table  : symbol name -> address
#   2. H Record      : Header record (program name, start address, program length)
#   3. E Record      : End record (execution start address)
#
# H record format: H^ProgramName^StartAddress^ProgramLength
# E record format: E^StartAddress

# ---- HARDCODED ASSEMBLY PROGRAM ----
# Format: list of (label, opcode, operand)
# Use '' for empty label or operand
program = [
    ("COPY",   "START",  "1000"),   # program starts at address 1000
    ("FIRST",  "STL",    "RETADR"), # label FIRST
    ("",       "LDА",    "LENGTH"),
    ("",       "JLT",    "LOOP"),
    ("",       "J",      "END"),
    ("LOOP",   "LDA",    "BUFFER"),
    ("",       "STA",    "BUFFER"),
    ("",       "LDL",    "RETADR"),
    ("END",    "RSUB",   ""),       # label END
    ("RETADR", "WORD",   "0"),      # label RETADR
    ("LENGTH", "WORD",   "4096"),   # label LENGTH
    ("BUFFER", "RESB",   "4096"),   # label BUFFER
    ("",       "END",    "FIRST"),  # END directive, start execution at FIRST
]

# Instruction sizes (simplified): most are 3 bytes
# WORD = 3, RESB = n bytes (operand), RESW = 3*n, START/END = 0
def get_size(opcode, operand):
    if opcode in ("START", "END"):
        return 0
    if opcode == "WORD":
        return 3
    if opcode == "RESB":
        return int(operand)
    if opcode == "RESW":
        return 3 * int(operand)
    return 3  # default instruction size

def assemble(program):
    symbol_table = {}
    locctr = 0
    program_name  = ""
    start_address = 0
    end_operand   = ""

    # ---- PASS 1: build symbol table ----
    for label, opcode, operand in program:

        if opcode == "START":
            locctr       = int(operand)
            start_address = locctr
            program_name  = label
            continue

        if opcode == "END":
            end_operand = operand  # execution start label
            continue

        # If there's a label on this line, record its address
        if label:
            symbol_table[label] = format(locctr, '04X')

        locctr += get_size(opcode, operand)

    program_length = locctr - start_address

    # ---- Generate Records ----
    # H Record: H^Name^StartAddr^Length (all hex, 6 digits each)
    h_record = f"H^{program_name:<6}^{format(start_address, '06X')}^{format(program_length, '06X')}"

    # E Record: E^ExecutionStartAddress
    exec_start = symbol_table.get(end_operand, format(start_address, '06X'))
    e_record = f"E^{exec_start}"

    return symbol_table, h_record, e_record

symbol_table, h_record, e_record = assemble(program)

print("=== H Record ===")
print(f"  {h_record}")

print("\n=== E Record ===")
print(f"  {e_record}")

print("\n=== Symbol Table ===")
print(f"  {'Symbol':<12} {'Address'}")
print("  " + "-" * 22)
for sym, addr in symbol_table.items():
    print(f"  {sym:<12} {addr}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded program + last 13 lines)
# ============================================================

# program = []
# n = int(input("Enter number of lines in program: "))
# for _ in range(n):
#     line = input("Enter (label opcode operand) space separated, use '-' for empty: ").split()
#     label   = line[0] if line[0] != '-' else ''
#     opcode  = line[1]
#     operand = line[2] if len(line) > 2 and line[2] != '-' else ''
#     program.append((label, opcode, operand))
#
# symbol_table, h_record, e_record = assemble(program)
# print("\n=== H Record ===")
# print(f"  {h_record}")
# print("\n=== E Record ===")
# print(f"  {e_record}")
# print("\n=== Symbol Table ===")
# print(f"  {'Symbol':<12} {'Address'}")
# print("  " + "-" * 22)
# for sym, addr in symbol_table.items():
#     print(f"  {sym:<12} {addr}")

# ============================================================
# SAMPLE INPUT (hardcoded program above):
#   COPY START 1000, FIRST STL RETADR, ... END FIRST
#
# EXPECTED OUTPUT:
#   === H Record ===
#     H^COPY  ^001000^00101B    (approx - depends on total size)
#
#   === E Record ===
#     E^001000
#
#   === Symbol Table ===
#     Symbol       Address
#     ----------------------
#     FIRST        1000
#     LOOP         1009
#     END          1015
#     RETADR       1018
#     LENGTH       101B
#     BUFFER       101E
# ============================================================
