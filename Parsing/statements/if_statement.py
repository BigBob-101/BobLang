from ..expressions.expression import Expression
from ..node import Node

class IFStatement(Node):
    def __init__(self,keyword, condition,than, value):
        self.keyword = keyword
        self.condition = condition
        self.than = than
        self.value = value

    def nodes(self):
        return [self.keyword, self.condition, self.than, self.value]

    @classmethod
    def construct(cls, parser):
        
        keyword = parser.expecting_of("IFStatement")
        condition = Expression.construct(parser)

        than = parser.expecting_of("ThanStatement")

        from .statement import Statement
        value = Statement.construct(parser)

        return cls(keyword, condition, than, value)

    def interpret(self, dict):
        if self.condition.interpret(dict):
            return self.value.interpret(dict)
        else:
            return 
