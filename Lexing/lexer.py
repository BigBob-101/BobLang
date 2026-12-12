from util.error import LanguageError
from .token import Token

import string

INT = "Int"
FLOAT = "Float"
PLUS = "Plus"
MINUS = "Minus"
MUL = "Mul"
DIV = "Div"
LPAR = "Lparen"
RPAR = "Rparen"
NUMBERS = "1234567890."
LETTERS = string.ascii_letters

VARDECLARATION = "VariableDeclaration"
RETURNSTATEMENT = "ReturnStatement"
IDENTIFIER = "Identifier"
EQUALS = "Equals"
IFSTATEMENT = "IfStatement"
ELIFSTATEMENT = "ElifStatement"
ELSESTATEMENT = "ElseStatement"
WHILESTATEMENT = "WhileStatement"

EOF = "EOF"

KEYWORDS = [
    "thisnum", #int or any number, variable_declaration
    "bobturn", #return
    "brint", #print
    "bif", #if statement
    "belse", #else statment
    "bile", #while
    "bor" #for 
    ]

class LexerError(LanguageError):
    pass

class Lexer:
    def __init__(self):
        self.line = None

    def new_token(self, kind):
        return Token(kind, self.line)

    def make_tokens(self, line):
        self.line = line
        tokens = []

        while not self.line.finished():
            self.ignore_spaces()
            if self.line.finished(): break

            tokens += [self.make_token()]

        tokens += [self.new_token(EOF)]

        return tokens

    def ignore_spaces(self):
        while self.line.curr().isspace(): #and self.line.curr() != "\n":
            self.line.take()
            self.line.ignore()

    #goes to a function for each token type 
    def make_token(self):
        if self.line.curr() == '+':
            self.line.take()
            return self.new_token(PLUS)
        
        elif self.line.curr() == '-':
            self.line.take()
            return self.new_token(MINUS)
        
        elif self.line.curr() == '*':
            self.line.take()
            if self.line.curr() == "*":
                self.line.take()
                return self.new_token("operator")
            return self.new_token(MUL)
        
        elif self.line.curr() == "/":
            self.line.take()
            return self.new_token(DIV)
        
        elif self.line.curr() == "(":
            self.line.take()
            return self.new_token(LPAR)
        
        elif self.line.curr() == ")":
            self.line.take()
            return self.new_token(RPAR)
        
        elif self.line.curr() in NUMBERS:
            return self.make_number()
        
         #Keyword (int,float,if,else,while,for,return)
        elif self.line.curr() in LETTERS+"_":
            return self.make_keyword()

        elif self.line.curr() == "=":
            self.line.take()
            #check if the next char is = for the future
            return self.new_token(EQUALS)
        
        elif self.line.curr() in "|_^":
            return self.make_punctuator()
        
        #operators add: = == != < >
        elif self.line.curr() in "~%<>!":
            return self.make_operator()
    
        self.line.take()
        raise LexerError(self.new_token("?"), "Unrecognized Symbol")

    def make_punctuator(self):
        self.line.take()
        return self.new_token("Punctuator")

    def make_operator(self):
        op = self.line.take()
        if op == "=" and self.line.curr() == "=":
            self.line.take()
        return self.new_token("Operator")

    def make_number(self):
        while self.line.curr() in NUMBERS:
            self.line.take()

        #make it distiguish between float and int
        if self.line.taken().count(".") < 2:
            if self.line.taken().count(".") == 1:
                return self.new_token(FLOAT)
            else:
                return self.new_token(INT)

        raise LexerError(self.new_token("Number"), "Numbers can have, at most, one decimal point")

    def make_keyword(self):
        #keep this simple for now change later and add functions for declarations or return statements and other labels
        while self.line.curr() in LETTERS + "_"+NUMBERS and not self.line.finished():
            self.line.take()
    
        if self.line.taken() in KEYWORDS:
            if self.line.taken() == "thisnum":
                return self.new_token(VARDECLARATION)
            elif self.line.taken() == "bobturn":
                return self.new_token(RETURNSTATEMENT)
            #add more statements or loops
        else:
            if self.line.taken() == "_":
                return self.make_operator()
            return self.new_token(IDENTIFIER)