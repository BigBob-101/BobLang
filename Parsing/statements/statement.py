from abc import ABC
from .variable_declaration import VariableDeclaration
from .return_statement import ReturnStatement
from ..node import Node

#check the first token in the list make sure it is a keyword or send an error message
class Statement(Node, ABC):
    @classmethod
    def construct(cls, parser):
        if parser.next().has("thisnum"):
            return VariableDeclaration.construct(parser)
        elif parser.next().has("bobturn"):
            return ReturnStatement.construct(parser)
        return parser.expecting_of("VariableDecloration")