grammar WhileLang;

program: statement* EOF;

statement
    : varDecl ';'                              #VarDeclaration
    | assignment ';'                            #Assignment
    | ifStatement                                #IfStatement
    | whileStatement                             #WhileStatement
    | block                                      #BlockStatement
    ;

varDecl: type ID ('=' expr)?;
assignment: ID '=' expr;
ifStatement: 'if' '(' expr ')' statement ('else' statement)?;
whileStatement: 'while' '(' expr ')' statement;
block: '{' statement* '}';

type: 'int' | 'string' | 'bool';

expr
    : expr '||' expr                           #LogicalOrExpr
    | expr '&&' expr                           #LogicalAndExpr
    | expr '==' expr                           #EqualityExpr
    | expr '!=' expr                           #InequalityExpr
    | expr '<' expr                            #LessThanExpr
    | expr '>' expr                            #GreaterThanExpr
    | expr '<=' expr                           #LessEqualExpr
    | expr '>=' expr                           #GreaterEqualExpr
    | expr '+' expr                            #AddExpr
    | expr '-' expr                            #SubExpr
    | expr '*' expr                            #MulExpr
    | expr '/' expr                            #DivExpr
    | '(' expr ')'                             #ParenExpr
    | INT                                      #IntLiteral
    | STRING                                   #StringLiteral
    | BOOL                                     #BoolLiteral
    | ID                                       #IdExpr
    ;

BOOL: 'true' | 'false';
INT: [0-9]+;
STRING: '"' (~["\\] | '\\' .)* '"';
ID: [a-zA-Z_] [a-zA-Z_0-9]*;
WS: [ \t\r\n]+ -> skip;
COMMENT: '//' ~[\r\n]* -> skip;
