from abc import ABC
from util.error import LanguageError
from .variable_declaration import VariableDeclaration
from .variable_assignment import VariableAssignment
from .return_statement import ReturnStatement
from .if_statement import IFStatement
from ..node import Node

#check the first token in the list make sure it is a keyword or send an error message
class Statement(Node, ABC):
    @classmethod
    def construct(cls, parser):
        if parser.curr().has("thisnum"):
            return VariableDeclaration.construct(parser)
        elif parser.curr().has("bobturn"):
            return ReturnStatement.construct(parser)
        elif parser.curr().has("bif"):
            return IFStatement.construct(parser)
        elif parser.curr().of("Identifier"):
            if  parser.curr().string in parser.dict:
                return VariableAssignment.construct(parser)
            raise LanguageError(parser.curr(), f"{parser.curr()} is undefined")
        return parser.expecting_of("Keyword")