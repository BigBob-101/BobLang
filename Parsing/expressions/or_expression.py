from .and_expression import ANDExpression
from ..node import BinaryNode

class ORExpression(BinaryNode):
    @classmethod
    def construct(cls, parser):
        return cls.construct_binary(parser, cls, ANDExpression, ["OR"])

    def interpret(self, dict):
        left = self.left.interpret(dict)
        right = self.right.interpret(dict)

        return left or right
