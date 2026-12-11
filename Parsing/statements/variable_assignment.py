from ..node import Node
from ..expressions.expression import Expression

class VariableAssignment(Node):
    def __init__(self, var, assign):
        self.var = var
        self.assign = assign

    def nodes(self):
        return [self.var, self.assign]

    @classmethod
    def construct(cls, parser):
        var = parser.expecting_of("Identifier")
        parser.expecting_of("Equals")
        assign = Expression.construct(parser) 
        
        return cls(var, assign)
        
        #raise an error
        parser.ParserError(parser.next(), f"Expecting a number")
        

    def interpret(self, dict):
        dict[self.var.string] = self.assign.interpret(dict)
        return dict