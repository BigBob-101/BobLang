from .not_expression import NOTExpression
from ..node import BinaryNode

class ANDExpression(BinaryNode):
    @classmethod
    def construct(cls,parser):
        return cls.construct_binary(parser, cls, NOTExpression, ["AND"])

    def interpret(self, dict):
        left = self.left.interpret(dict)
        right = self.right.interpret(dict)

        return left and right