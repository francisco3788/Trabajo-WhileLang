from antlr4 import CommonTokenStream, FileStream, InputStream
from grammar.WhileLangLexer import WhileLangLexer
from grammar.WhileLangParser import WhileLangParser
from src.semantic.semantic_visitor import SemanticVisitor


def analyze_file(path: str) -> SemanticVisitor:
    input_stream = FileStream(path, encoding='utf-8')
    lexer = WhileLangLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = WhileLangParser(token_stream)
    tree = parser.program()

    visitor = SemanticVisitor()
    visitor.visit(tree)
    return visitor


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Analizador semántico de WhileLang')
    parser.add_argument('source', help='Archivo fuente WhileLang')
    args = parser.parse_args()

    visitor = analyze_file(args.source)
    if visitor.errors:
        print('Se encontraron errores semánticos:')
        for error in visitor.errors:
            print(error)
    else:
        print('Análisis semántico completado sin errores.')
