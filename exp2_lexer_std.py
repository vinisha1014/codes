# Experiment 2: Lexical Analyser using State Transition Diagram
# Manually implements a state machine to recognize tokens
# States: START, IN_ID, IN_NUM, IN_OP
# Recognizes: keywords, identifiers, numbers, operators, punctuation

# Keywords list - anything that matches identifier pattern but is in this list is a keyword
KEYWORDS = {'int', 'float', 'if', 'else', 'while', 'return', 'switch'}

# Single char operators and punctuation
OPERATORS   = set('+-*/=<>')
PUNCTUATION = set('(){};')

def tokenize(source):
    tokens = []
    i = 0
    n = len(source)

    while i < n:
        ch = source[i]

        # Skip whitespace
        if ch in ' \t\n':
            i += 1
            continue

        # --- State: IN_ID ---
        # If char is letter or underscore, start collecting identifier/keyword
        if ch.isalpha() or ch == '_':
            j = i
            while j < n and (source[j].isalnum() or source[j] == '_'):
                j += 1
            word = source[i:j]
            # Check if the collected word is a keyword
            if word in KEYWORDS:
                tokens.append(('KEYWORD', word))
            else:
                tokens.append(('IDENTIFIER', word))
            i = j
            continue

        # --- State: IN_NUM ---
        # If char is digit, collect full integer or decimal number
        if ch.isdigit():
            j = i
            while j < n and source[j].isdigit():
                j += 1
            # Check for decimal part
            if j < n and source[j] == '.':
                j += 1
                while j < n and source[j].isdigit():
                    j += 1
            tokens.append(('NUMBER', source[i:j]))
            i = j
            continue

        # --- State: IN_OP ---
        # Handle == before = so we dont split it
        if ch == '=' and i + 1 < n and source[i + 1] == '=':
            tokens.append(('OPERATOR', '=='))
            i += 2
            continue

        if ch in OPERATORS:
            tokens.append(('OPERATOR', ch))
            i += 1
            continue

        if ch in PUNCTUATION:
            tokens.append(('PUNCTUATION', ch))
            i += 1
            continue

        # Anything else is unknown
        tokens.append(('UNKNOWN', ch))
        i += 1

    return tokens

# ---- HARDCODED INPUT ----
source_code = "int x = 10; if(x > 5) return x;"

print("--- Lexical Analysis Output ---")
print(f"Input: {source_code}\n")

result = tokenize(source_code)
for token_type, value in result:
    print(f"{token_type:<12}: {value}")


# ============================================================
# INPUT-TAKING VERSION (uncomment below, comment above 3 lines)
# ============================================================

# source_code = input("Enter source code: ")
# print("\n--- Lexical Analysis Output ---")
# result = tokenize(source_code)
# for token_type, value in result:
#     print(f"{token_type:<12}: {value}")

# ============================================================
# SAMPLE INPUT:
#     int x = 10; if(x > 5) return x;
#
# EXPECTED OUTPUT:
#     --- Lexical Analysis Output ---
#     Input: int x = 10; if(x > 5) return x;
#
#     KEYWORD     : int
#     IDENTIFIER  : x
#     OPERATOR    : =
#     NUMBER      : 10
#     PUNCTUATION : ;
#     KEYWORD     : if
#     PUNCTUATION : (
#     IDENTIFIER  : x
#     OPERATOR    : >
#     NUMBER      : 5
#     PUNCTUATION : )
#     KEYWORD     : return
#     IDENTIFIER  : x
#     PUNCTUATION : ;
# ============================================================
