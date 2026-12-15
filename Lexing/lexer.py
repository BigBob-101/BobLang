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

#Comparison Operators
GTHAN = "GreaterThan"
LTHAN = "LessThan"
EQUALTO = "EqualTo"
NOTEQUALTO = "NotEqualTo"
GTHANEQ = "GreaterThanEqual"
LTHANEQ = "LessThanEqual"

VARDECLARATION = "VariableDeclaration"
RETURNSTATEMENT = "ReturnStatement"
IDENTIFIER = "Identifier"
EQUALS = "Equals"
IFSTATEMENT = "IFStatement"
THANSTATEMENT = "ThanStatement"
ELIFSTATEMENT = "ElifStatement"
ELSESTATEMENT = "ElseStatement"
FORSTATEMENT = "ForStatement"
WHILESTATEMENT = "WhileStatement"

AND = "AND"
OR = "OR"
NOT = "NOT"

EOF = "EOF"

KEYWORDS = [
    "thisnum", #int or any number, variable_declaration
    "bobturn", #return
    "brint", #print
    "bif", #if statement
    "than",
    "belif", #ifelse statement
    "belse", #else statment
    "bile", #while
    "bor", #for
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
        #PLUS SIGN
        if self.line.curr() == '+':
            self.line.take()
            return self.new_token(PLUS)
        #MINUS SIGN
        elif self.line.curr() == '-':
            self.line.take()
            return self.new_token(MINUS)
        #MULTIPLICATION SIGN / EXPONTENTIAL OPERATOR
        elif self.line.curr() == '*':
            self.line.take()
            if self.line.curr() == "*":
                self.line.take()
                return self.new_token("operator")
            return self.new_token(MUL)
        #DIVIDE SIGN
        elif self.line.curr() == "/":
            self.line.take()
            return self.new_token(DIV)
        #LEFT PARENTHESE 
        elif self.line.curr() == "(":
            self.line.take()
            return self.new_token(LPAR)
        #RIGHT PARENTHESE
        elif self.line.curr() == ")":
            self.line.take()
            return self.new_token(RPAR)
        #NUMBERS
        elif self.line.curr() in NUMBERS:
            return self.make_number()
        #GREATER/LESS THAN
        elif self.line.curr() == ">":
            self.line.take()
            if self.line.curr() == "=":
                self.line.take()
                return self.new_token(GTHANEQ)
            return self.new_token(GTHAN)
        
        elif self.line.curr() == "<":
            self.line.take()
            if self.line.curr() == "=":
                self.line.take()
                return self.new_token(LTHANEQ)
            return self.new_token(LTHAN)

        elif self.line.curr() in LETTERS+"_":
            return self.make_keyword()

        elif self.line.curr() == "=":
            self.line.take()
            if self.line.curr() == "=":
                self.line.take()
                return self.new_token(EQUALTO)
            return self.new_token(EQUALS)
        elif self.line.curr() == "!":
            self.line.take()
            if self.line.curr() == "=":
                self.line.take()
                return self.new_token(NOTEQUALTO)
        
        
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
        while self.line.curr() in LETTERS +"_"+ NUMBERS and not self.line.finished():
            self.line.take()
    
        if self.line.taken() in KEYWORDS:
            if self.line.taken() == "thisnum":
                return self.new_token(VARDECLARATION)
            elif self.line.taken() == "bif":
                return self.new_token(IFSTATEMENT)
            elif self.line.taken() == "than":
                return self.new_token(THANSTATEMENT)
            elif self.line.taken() == "belif":
                return self.new_token(ELIFSTATEMENT)
            elif self.line.taken() == "belse":
                return self.new_token(ELSESTATEMENT)
            elif self.line.taken() == "bobturn":
                return self.new_token(RETURNSTATEMENT)
        elif self.line.taken() == "AND":
            return self.new_token(AND)
        elif self.line.taken() == "OR":
            return self.new_token(OR)
        elif self.line.taken() == "NOT":
            return self.new_token(NOT)
        #add more statements 
        else:
            if self.line.taken() == "_":
                return self.make_operator()
            return self.new_token(IDENTIFIER)