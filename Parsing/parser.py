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
    def curr(self):
        return self.tokens[self.i]

    #return the current token then go up in the list
    def take(self):
        token = self.curr()
        self.i += 1
        return token
    
    #check what char token is currently in the list
    def expecting_has(self, *strings):
        if self.curr().has(*strings):
            return self.take()

        raise ParserError(self.curr(), f"Expecting has {strings}")

    #check what the current char token type is 
    def expecting_of(self, *kinds):
        if self.curr().of(*kinds):
            return self.take()
        elif kinds == "Keyword":
            raise ParserError(self.curr(), f"Expecting of {kinds}")
                
        raise ParserError(self.curr(), f"Expecting of {kinds}")
    
    #give the self values and begin to traverse through the files
    def make_tree(self, tokens, dict):
        #make sure that when a variable and number are called they can get the variable value
        self.tokens, self.i, self.j = tokens, 0, 0 #j is for when there is a error and can tell which line has an error
        self.dict = dict
        node = Statement.construct(self)

        if self.curr().has("EOF"):
            self.j += 1
            return node
        
        raise ParserError(self.curr(), f"Unexpected token {self.curr()}")