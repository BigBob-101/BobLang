from ..expressions.expression import Expression
from ..node import Node

class IFStatement(Node):
    def __init__(self, keyword, condition, than, value):
        self.keyword = keyword
        self.condition = condition
        self.than = than
        self.value = value

    def nodes(self):
        return [self.keyword, self.condition, self.than, self.value]

    @classmethod
    def construct(cls, parser):
        
        keyword = parser.expecting_of("IFStatement")
        condition = [Expression.construct(parser)]

        than = parser.expecting_of("ThanStatement")

        from .statement import Statement
        value = [Statement.construct(parser)]

        while parser.curr().of("ElifStatement"):
            keyword = parser.expecting_of("ElifStatement")
            condition.append(Expression.construct(parser))
            
            than = parser.expecting_of("ThanStatement")
            
            from .statement import Statement
            value.append(Statement.construct(parser))

        if parser.curr().of("ElseStatement"):
            keyword = parser.expecting_of("ElseStatement")
            from .statement import Statement
            value.append(Statement.construct(parser))
            
        return cls(keyword, condition, than, value)

    def interpret(self, dict):
        for i in range(len(self.condition)):
            if  self.condition[i].interpret(dict):
                return self.value[i].interpret(dict)
        if self.keyword.string == "belse":
            return self.value[-1].interpret(dict)
        else:
            return 
