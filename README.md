# Trabajo-WhileLang

Proyecto de laboratorio para análisis semántico de WhileLang con ANTLR4 y Python.

## Estructura del proyecto

- `grammar/WhileLang.g4`: gramática ANTLR4 del lenguaje WhileLang.
- `grammar/WhileLangLexer.py`, `grammar/WhileLangParser.py`, `grammar/WhileLangVisitor.py`: módulos generados por ANTLR4.
- `src/semantic/semantic_visitor.py`: implementación del Visitor semántico.
- `src/semantic/symbol_table.py`: tabla de símbolos y control de scopes.
- `src/main.py`: ejecutable principal para el análisis semántico.
- `tests/test_semantic.py`: conjunto de pruebas unitarias de semántica.
- `requirements.txt`: dependencias de Python.

## Generación de los archivos ANTLR

Instalar ANTLR4 y generar los archivos de Python:

```bash
pip install -r requirements.txt
antlr4 -Dlanguage=Python3 -visitor -no-listener grammar/WhileLang.g4
```

## Ejecución del analizador

```bash
python src/main.py ruta/al/programa.while
```

## Pruebas unitarias

```bash
python -m unittest tests.test_semantic
```
