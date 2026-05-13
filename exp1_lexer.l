%{
/*
   Experiment 1: Lexical Analyser using Lex Tool
   Recognizes: keywords, identifiers, numbers, operators, punctuation
   Compile: lex exp1_lexer.l && gcc lex.yy.c -o lexer -ll
   Run: ./lexer
*/
#include <stdio.h>
%}

%%

/* Keywords must come BEFORE identifier rule so "int" isnt matched as identifier */
"int"       { printf("KEYWORD     : %s\n", yytext); }
"float"     { printf("KEYWORD     : %s\n", yytext); }
"if"        { printf("KEYWORD     : %s\n", yytext); }
"else"      { printf("KEYWORD     : %s\n", yytext); }
"while"     { printf("KEYWORD     : %s\n", yytext); }
"return"    { printf("KEYWORD     : %s\n", yytext); }
"switch"    { printf("KEYWORD     : %s\n", yytext); }

/* Identifier: letter or _ followed by letters/digits/_ */
[a-zA-Z_][a-zA-Z0-9_]*   { printf("IDENTIFIER  : %s\n", yytext); }

/* Integer or decimal number */
[0-9]+(\.[0-9]+)?         { printf("NUMBER      : %s\n", yytext); }

/* == must come before = so it doesnt get split into two = tokens */
"=="  { printf("OPERATOR    : %s\n", yytext); }
"="   { printf("OPERATOR    : %s\n", yytext); }
"+"   { printf("OPERATOR    : %s\n", yytext); }
"-"   { printf("OPERATOR    : %s\n", yytext); }
"*"   { printf("OPERATOR    : %s\n", yytext); }
"/"   { printf("OPERATOR    : %s\n", yytext); }
"<"   { printf("OPERATOR    : %s\n", yytext); }
">"   { printf("OPERATOR    : %s\n", yytext); }

/* Punctuation */
"("   { printf("PUNCTUATION : %s\n", yytext); }
")"   { printf("PUNCTUATION : %s\n", yytext); }
"{"   { printf("PUNCTUATION : %s\n", yytext); }
"}"   { printf("PUNCTUATION : %s\n", yytext); }
";"   { printf("PUNCTUATION : %s\n", yytext); }

/* Skip whitespace and newlines silently */
[ \t\n]   { }

/* Anything unrecognized */
.     { printf("UNKNOWN     : %s\n", yytext); }

%%

/* HARDCODED MAIN - scans a fixed string, no typing needed */
int main() {
    printf("--- Lexical Analysis Output ---\n");
    yy_scan_string("int x = 10; if(x > 5) return x;");
    yylex();
    return 0;
}

int yywrap() { return 1; }

/*
   ============================================================
   INPUT-TAKING VERSION (uncomment this, comment above main)
   ============================================================

   int main() {
       printf("Enter code (Ctrl+D to end):\n");
       yylex();
       return 0;
   }

   ============================================================
   SAMPLE INPUT:
       int x = 10; if(x > 5) return x;

   EXPECTED OUTPUT:
       --- Lexical Analysis Output ---
       KEYWORD     : int
       IDENTIFIER  : x
       OPERATOR    : =
       NUMBER      : 10
       PUNCTUATION : ;
       KEYWORD     : if
       PUNCTUATION : (
       IDENTIFIER  : x
       OPERATOR    : >
       NUMBER      : 5
       PUNCTUATION : )
       KEYWORD     : return
       IDENTIFIER  : x
       PUNCTUATION : ;
   ============================================================
*/
