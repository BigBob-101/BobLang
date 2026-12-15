from abc import ABC
from .or_expression import ORExpression
from ..node import Node

class Expression(Node, ABC):
    @classmethod
    def construct(cls, parser):
        return ORExpression.construct(parser)