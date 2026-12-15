from .comparison_expression import ComparisonExpression
from ..node import Node

class NOTExpression(Node):
    def __init__(self, op, expression):
        self.op = op
        self.expression = expression
    
    def nodes(self):
        return [self.op, self.expression]

    @classmethod
    def construct(cls, parser):
        if parser.curr().has("NOT"):
            op = parser.take()
            expression = NOTExpression.construct(parser)
            return NOTExpression(op, expression)
            
        return ComparisonExpression.construct(parser)

    def interpret(self, dict):
        value = self.expression.interpret(dict)
        return not value

