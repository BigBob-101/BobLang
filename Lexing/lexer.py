from util.error import LanguageError
from .token import Token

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

        tokens += [self.new_token("Punctuator")]

        return tokens

    def ignore_spaces(self):
        while self.line.next().isspace() and self.line.next() != "\n":
            self.line.take()
            self.line.ignore()

    #goes to a fucntion for each token type 
    def make_token(self):
        #punctuator add: {} , ; :
        if self.line.next() in "()|_^'{''}',:":
            return self.make_punctuator()

        #operators add: = == != < >
        if self.line.next() in "~+-*/%=<>!":
            return self.make_operator()

        #numbers
        if self.line.next() in "0123456789.":
            return self.make_number()
        
    #Keyword (int,float,if,else,while,for,return)
        if self.line.next().isalpha():
            return self.make_keyword()

        if self.line.next() in "\n":
            self.line.take()
            return self.new_token("NewLine")

        self.line.take()
        raise LexerError(self.new_token("?"), "Unrecognized Symbol")

    def make_punctuator(self):
        self.line.take()
        return self.new_token("Punctuator")

    def make_operator(self):
        op = self.line.take()

        if op == "*" and self.line.next() == "*":
            self.line.take()

        if op == "=" and self.line.next() == "=":
            self.line.take()


        return self.new_token("Operator")

    def make_number(self):
        while self.line.next() in "0123456789.":
            self.line.take()

        if self.line.taken().count(".") < 2:
            return self.new_token("Number")

        raise LexerError(self.new_token("Number"), "Numbers can have, at most, one decimal point")

    def make_keyword(self):
            #keep this simple for now change later and add functions for declarations or return statements and other labels
            keywords = [
                        "thisnum", #int or any number, variable_declaration
                        "float", #may not use
                        "bif", #if statement
                        "belse", #else statment
                        "bile", #while
                        "bor", #for 
                        "bobturn" #return, 
                            ]
            while self.line.next().isalpha() and not self.line.finished():
                self.line.take()
    
            if self.line.taken() in keywords:
                if self.line.taken() == "thisnum":
                    return self.new_token("VariableDecloration")
                else:
                    return self.new_token("ReturnStatement")
            else:
                return self.new_token("Identifier")