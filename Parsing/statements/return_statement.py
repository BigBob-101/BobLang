from ..expressions.expression import Expression
from ..node import Node

class ReturnStatement(Node):
    def __init__(self, keyword, value):
        self.keyword = keyword
        self.value = value

    def nodes(self):
        return [self.keyword, self.value]
    
    @classmethod
    def construct(cls, parser):
        #after it should print out the output itself
        keyword = parser.expecting_of("ReturnStatement")
        value = Expression.construct(parser)
        
        return cls(keyword, value)

    def interpret(self, dict):
        value = self.value.interpret(dict)
        print("Output: "+ str(value))
        return value
    