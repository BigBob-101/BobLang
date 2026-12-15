from .additive_expression import AdditiveExpression
from ..node import BinaryNode

class ComparisonExpression(BinaryNode):
    @classmethod
    def construct(cls, parser):
        return cls.construct_binary(parser, cls, AdditiveExpression, [">", ">=","<", "<=", "==", "!="])

    def interpret(self, dict):
        left = self.left.interpret(dict)
        right = self.right.interpret(dict)

        match self.op.string:
            case ">":
                return left > right
            case ">=":
                return left >= right
            case "<":
                return left < right
            case "<=":
                return left <= right
            case "==":
                return left == right
            case "!=":
                return left != right
            
        
