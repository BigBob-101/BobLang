from .unary_expression import UnaryExpression
from ..node import BinaryNode

class ExponentialExpression(BinaryNode):
    @classmethod
    def construct(cls, parser):
        node = UnaryExpression.construct(parser)

        if not parser.next().has("**"):
            return node

        op = parser.take()
        right = ExponentialExpression.construct(parser)
        return ExponentialExpression(node, op, right)

    def interpret(self,dict):
        left = self.left.interpret(dict)
        right = self.right.interpret(dict)
        return left ** right
    