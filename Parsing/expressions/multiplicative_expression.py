from .exponential_expression import ExponentialExpression
from ..node import BinaryNode

class MultiplicativeExpression(BinaryNode):
    @classmethod
    def construct(cls, parser):
        return cls.construct_binary(parser, cls, ExponentialExpression, ["*", "/", "%"])

    def interpret(self, dict):
        left = self.left.interpret(dict)
        right = self.right.interpret(dict)

        match self.op.string:
            case "*":
                return left * right
            case "/":
                return left / right
            case "%":
                return left % right