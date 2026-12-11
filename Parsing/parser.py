from .expressions.expression import Expression
from .statements.statement import Statement
from util.error import LanguageError

class ParserError(LanguageError):
    pass

class Parser:
    @property
    def expression(self):
        return Expression

    @property
    def statement(self):
        return Statement

    #initial values given
    def __init__(self):
        self.tokens = None
        self.i = -1
        self.j = -1

    #return the current token in the list
    def next(self):
        return self.tokens[self.i]

    #return the current token then go up in the list
    def take(self):
        token = self.next()
        self.i += 1
        return token
    
    #check what char token is currently in the list
    def expecting_has(self, *strings):
        if self.next().has(*strings):
            return self.take()

        raise ParserError(self.next(), f"Expecting has {strings}")

    #check what the current char token type is 
    def expecting_of(self, *kinds):
        if self.next().of(*kinds):
            return self.take()
        elif kinds == "Keyword":
            raise ParserError(self.next(), f"Expecting of {kinds}")
                
        raise ParserError(self.next(), f"Expecting of {kinds}")
    
    #give the self values and begin to traverse through the files
    def make_tree(self, tokens):
        #make sure that when a variable and number are called they can get the variable value
        self.tokens, self.i, self.j = tokens, 0, 0 #j is for when there is a error and can tell which line has an error
        node = Statement.construct(self)

        if self.next().has("EOF"):
            self.j += 1
            return node
        
        raise ParserError(self.next(), f"Unexpected token {self.next()}")