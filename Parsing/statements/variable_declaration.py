from .variable_assignment import VariableAssignment
from ..node import Node

class VariableDeclaration(Node):
    def __init__(self, keyword, assign):
        self.keyword = keyword
        self.assign = assign

    def nodes(self):
        return [self.keyword, self.assign]

    @classmethod
    def construct(cls, parser):
        keyword = parser.expecting_of("VariableDeclaration","Identifier")
        assign = VariableAssignment.construct(parser)
        return cls(keyword, assign)

    def interpret(self,dict):
        expression = self.assign.interpret(dict)
        return expression


