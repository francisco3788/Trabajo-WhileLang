import unittest

from antlr4 import CommonTokenStream, InputStream
from grammar.WhileLangLexer import WhileLangLexer
from grammar.WhileLangParser import WhileLangParser
from src.semantic.semantic_visitor import SemanticVisitor


def parse_program(source: str):
    input_stream = InputStream(source)
    lexer = WhileLangLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = WhileLangParser(token_stream)
    return parser.program()


class SemanticAnalysisTest(unittest.TestCase):
    def test_undeclared_variable(self):
        tree = parse_program('x = 1;')
        visitor = SemanticVisitor()
        visitor.visit(tree)
        self.assertTrue(any('variable \'' in error and 'sin declaración previa' in error for error in visitor.errors))

    def test_type_mismatch_assignment(self):
        tree = parse_program('int a = "hola";')
        visitor = SemanticVisitor()
        visitor.visit(tree)
        self.assertTrue(any('asignación inválida' in error for error in visitor.errors))

    def test_redeclaration_same_scope(self):
        tree = parse_program('int x = 0; int x = 1;')
        visitor = SemanticVisitor()
        visitor.visit(tree)
        self.assertTrue(any('redeclaración de variable' in error for error in visitor.errors))

    def test_invalid_if_condition(self):
        tree = parse_program('string s = "texto"; if (s) { int x = 0; }')
        visitor = SemanticVisitor()
        visitor.visit(tree)
        self.assertTrue(any('condición de tipo inválido' in error for error in visitor.errors))


if __name__ == '__main__':
    unittest.main()
