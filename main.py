from Lexing.lexer import Lexer 
from Lexing.source_line import SourceLine
from Util.error import LanguageError

def main():
    print("BOB_Math: ")
    lexer = Lexer()

    while True:
        line = input("> ")
        if line == "exit": break
        if line == "": continue
        
        try:
            line = SourceLine(line)
            tokens = lexer.make_tokens(line)
            print(tokens)
        except LanguageError as error:
            print(error)
        
if __name__ == "__main__":
    main()