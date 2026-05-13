# Experiment 10: Macro Processor
#
# Given an ASM file, generate:
#   1. DEFTAB (Definition Table): stores macro name + body lines
#   2. NAMETAB (Name Table)     : stores macro names + index into DEFTAB
#
# Macro structure in ASM:
#   MACRO
#   MACRONAME [params]
#   ... body lines ...
#   MEND

# ---- HARDCODED ASM FILE CONTENT ----
# Each string is one line of the ASM file
asm_lines = [
    "MACRO",
    "INCR &A",          # macro name is INCR, parameter &A
    "LDA &A",
    "ADD ONE",
    "STA &A",
    "MEND",
    "",
    "MACRO",
    "DECR &B",          # macro name is DECR, parameter &B
    "LDA &B",
    "SUB ONE",
    "STA &B",
    "MEND",
    "",
    "START 100",        # main program starts here (not part of any macro)
    "INCR ALPHA",       # macro invocation
    "DECR BETA",
    "END"
]

def process_macros(asm_lines):
    deftab  = []   # list of (macro_name, [body lines])
    nametab = {}   # macro_name -> index in deftab

    i = 0
    while i < len(asm_lines):
        line = asm_lines[i].strip()

        if line == "MACRO":
            i += 1
            # Next line is macro name (and optional params)
            macro_header = asm_lines[i].strip()
            macro_name   = macro_header.split()[0]  # first token is name

            body = []
            i += 1
            # Collect lines until MEND
            while i < len(asm_lines) and asm_lines[i].strip() != "MEND":
                body.append(asm_lines[i].strip())
                i += 1

            # Record in NAMETAB: name -> deftab index
            nametab[macro_name] = len(deftab)
            deftab.append((macro_name, body))

        i += 1

    return deftab, nametab

deftab, nametab = process_macros(asm_lines)

print("=== NAMETAB (Name Table) ===")
print(f"  {'Macro Name':<15} {'DEFTAB Index'}")
print("  " + "-" * 30)
for name, idx in nametab.items():
    print(f"  {name:<15} {idx}")

print("\n=== DEFTAB (Definition Table) ===")
print(f"  {'Index':<8} {'Macro Name':<15} {'Body'}")
print("  " + "-" * 50)
for idx, (name, body) in enumerate(deftab):
    print(f"  {idx:<8} {name:<15} {body[0]}")
    for line in body[1:]:
        print(f"  {'':<8} {'':<15} {line}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment hardcoded asm_lines + last 14 lines)
# ============================================================

# asm_lines = []
# print("Enter ASM lines one by one. Type 'DONE' when finished:")
# while True:
#     line = input()
#     if line.strip() == "DONE":
#         break
#     asm_lines.append(line)
#
# deftab, nametab = process_macros(asm_lines)
# print("\n=== NAMETAB ===")
# print(f"  {'Macro Name':<15} {'DEFTAB Index'}")
# print("  " + "-" * 30)
# for name, idx in nametab.items():
#     print(f"  {name:<15} {idx}")
# print("\n=== DEFTAB ===")
# print(f"  {'Index':<8} {'Macro Name':<15} {'Body'}")
# print("  " + "-" * 50)
# for idx, (name, body) in enumerate(deftab):
#     print(f"  {idx:<8} {name:<15} {body[0]}")
#     for line in body[1:]:
#         print(f"  {'':<8} {'':<15} {line}")

# ============================================================
# SAMPLE INPUT:
#   MACRO
#   INCR &A
#   LDA &A
#   ADD ONE
#   STA &A
#   MEND
#   MACRO
#   DECR &B
#   LDA &B
#   SUB ONE
#   STA &B
#   MEND
#
# EXPECTED OUTPUT:
#   === NAMETAB ===
#     Macro Name      DEFTAB Index
#     ------------------------------
#     INCR            0
#     DECR            1
#
#   === DEFTAB ===
#     Index    Macro Name      Body
#     --------------------------------------------------
#     0        INCR            LDA &A
#                              ADD ONE
#                              STA &A
#     1        DECR            LDA &B
#                              SUB ONE
#                              STA &B
# ============================================================
