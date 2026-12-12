from math import floor, ceil
from ..node import Node, PrimaryNode
from util.error import LanguageError

class PrimaryExpression(Node):
    def __init__(self, left, expression, right):
        self.left = left
        self.expression = expression
        self.right = right

    def nodes(self):
        return [self.left, self.expression, self.right]

    @classmethod
    def construct(cls, parser):
        #check if character is a number or expression
        if not parser.curr().has("(", "|", "_", "^"):
            return Number.construct(parser)

        left = parser.take()
        expression = parser.expression.construct(parser)
        right = parser.expecting_has(")" if left.has("(") else left.string)

        return PrimaryExpression(left, expression, right)


    def interpret(self,dict):
        value = self.expression.interpret(dict)

        match self.left.string:
            case "(":
                return value
            case "|":
                return abs(value)
            case "_":
                return floor(value)
            case "^":
                return ceil(value)

class Number(PrimaryNode):
    @classmethod        
    def construct(cls, parser):
        if parser.curr().of("Int", "Float"):
            return Number(parser.expecting_of("Int", "Float"))
        elif parser.curr().of("Identifier"):
            return Number(parser.expecting_of("Identifier"))
        raise LanguageError(parser.curr(), "must be a number or punctuator")

    def interpret(self, assign_dict):
        if self.token.kind == "Identifier":
            if self.token.string in assign_dict:
                return assign_dict.get(self.token.string)
            #when the variable has not been assigned throw an error
            raise LanguageError(self.token, f"{self.token.string} has no value")
        else:
            return (float if "." in self.token.string else int)(self.token.string)