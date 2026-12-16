BobLang is a coding language I plan to develop as to better understand and learn languages as a whole.

can declare variables(names must start with an underscore or letter) and if a variable is already declared you can give it a different value with out declaring it again.
a return statement can be used to print out the output, all outputs must be numbers(int or float), 0/1 for true or false, does not support other types. 

1. Variable Declaration
Variables are declared using the thisnum keyword, followed by the variable name, an assignment operator, and a value.

Syntax:
thisnum <variable_name> = <value>

Examples:
thisnum x = 1
thisnum y = 5 + 5
thisnum result = x + y

2. Expressions
BOBLang supports mathematical expressions and variable references.

Example:
thisnum x = (10+5)/5
thisnum y = (3*9)/(9/3)
bobturn x + y

3. Return Statement
The bobturn keyword evaluates an expression and returns its result.

Syntax:
bobturn <expression>

Example:
thisnum x = 5
thisnum y = 10
bobturn x + y

Output: 15
by default bobturn will print out "Output: " beside number stated

4. Conditional Statements
BOBLang supports conditional execution through bif, belif, and belse.

K
Description
bif : Begins a conditional statement.

belif : Checks an additional condition if previous conditions were false.

belse : Executes when none of the preceding conditions are true.

than : Separates the condition from the statement to execute.

Syntax:
bif <condition> than <statement> belif <condition> than <statement> belse <statement>

Example:
thisnum x = 10
thisnum y = 5
bif x > y than bobturn x belif x < y than bobturn y belse bobturn 0




