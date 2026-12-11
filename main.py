from lexing.lexer import Lexer
from lexing.source_line import SourceLine
from parsing.parser import Parser
from util.error import LanguageError

def main():
    print("BOBLang: ")
    assign_dict = {}
    lexer = Lexer()
    parser = Parser()

    while True: 
        line = input("> ")
        if line == "qt": break
        if line == "": continue

        try:
            line = SourceLine(line)

            tokens = lexer.make_tokens(line) 
            #print(tokens)  

            tree = parser.make_tree(tokens)
            #print(tree)

            values = tree.interpret(assign_dict)
            #print("Output: "+ str(values))
        except LanguageError as error:
               print(error)
        
if __name__ == "__main__":
    main()