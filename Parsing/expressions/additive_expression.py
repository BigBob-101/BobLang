from .multiplicative_expression import MultiplicativeExpression
from ..node import BinaryNode


class AdditiveExpression(BinaryNode):
    @classmethod
    def construct(cls, parser):
        return cls.construct_binary(parser, cls, MultiplicativeExpression, ["+", "-"])

    def interpret(self,dict):
        left = self.left.interpret(dict)
        right = self.right.interpret(dict)

        return left - right if self.op.has("-") else left+right