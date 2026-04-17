from __future__ import annotations

from antlr4 import ParseTree
from grammar.WhileLangVisitor import WhileLangVisitor
from grammar.WhileLangParser import WhileLangParser
from src.semantic.symbol_table import SymbolTable


class SemanticVisitor(WhileLangVisitor):
    def __init__(self):
        super().__init__()
        self.symbol_table = SymbolTable()
        self.errors: list[str] = []

    def _report(self, message: str, ctx: ParseTree | None = None) -> None:
        if ctx is not None and hasattr(ctx, 'start'):
            line = ctx.start.line
            column = ctx.start.column
            self.errors.append(f'[{line}:{column}] {message}')
        else:
            self.errors.append(message)

    def visitProgram(self, ctx: WhileLangParser.ProgramContext):
        for child in ctx.statement():
            self.visit(child)
        return None

    def visitVarDeclaration(self, ctx: WhileLangParser.VarDeclarationContext):
        type_name = ctx.varDecl().type_().getText()
        name = ctx.varDecl().ID().getText()
        if self.symbol_table.exists_in_current_scope(name):
            self._report(f"Error semántico: redeclaración de variable '{name}' en el mismo ámbito.", ctx)
            return None
        self.symbol_table.define(name, type_name)
        initializer = ctx.varDecl().expr()
        if initializer is not None:
            expr_type = self.visit(initializer)
            if expr_type is not None and expr_type != type_name:
                self._report(
                    f"Error semántico: asignación inválida. La variable '{name}' tiene tipo {type_name} pero se asigna un valor de tipo {expr_type}.",
                    ctx,
                )
        return None

    def visitAssignment(self, ctx: WhileLangParser.AssignmentContext):
        name = ctx.ID().getText()
        symbol = self.symbol_table.resolve(name)
        if symbol is None:
            self._report(f"Error semántico: variable '{name}' utilizada sin declaración previa.", ctx)
            return None
        expr_type = self.visit(ctx.expr())
        if expr_type is not None and expr_type != symbol.type_name:
            self._report(
                f"Error semántico: asignación inválida. La variable '{name}' tiene tipo {symbol.type_name} pero se asigna un valor de tipo {expr_type}.",
                ctx,
            )
        return None

    def visitIfStatement(self, ctx: WhileLangParser.IfStatementContext):
        condition_type = self.visit(ctx.expr())
        if condition_type != 'bool':
            self._report(
                f"Error semántico: condición de tipo inválido en 'if'. Se esperaba bool, se encontró {condition_type}.",
                ctx,
            )
        self.visit(ctx.statement(0))
        if ctx.statement(1) is not None:
            self.visit(ctx.statement(1))
        return None

    def visitWhileStatement(self, ctx: WhileLangParser.WhileStatementContext):
        condition_type = self.visit(ctx.expr())
        if condition_type != 'bool':
            self._report(
                f"Error semántico: condición de tipo inválido en 'while'. Se esperaba bool, se encontró {condition_type}.",
                ctx,
            )
        self.visit(ctx.statement())
        return None

    def visitBlockStatement(self, ctx: WhileLangParser.BlockStatementContext):
        self.symbol_table.push_scope()
        for statement in ctx.block().statement():
            self.visit(statement)
        self.symbol_table.pop_scope()
        return None

    def visitIntLiteral(self, ctx: WhileLangParser.IntLiteralContext):
        return 'int'

    def visitStringLiteral(self, ctx: WhileLangParser.StringLiteralContext):
        return 'string'

    def visitBoolLiteral(self, ctx: WhileLangParser.BoolLiteralContext):
        return 'bool'

    def visitIdExpr(self, ctx: WhileLangParser.IdExprContext):
        name = ctx.ID().getText()
        symbol = self.symbol_table.resolve(name)
        if symbol is None:
            self._report(f"Error semántico: variable '{name}' utilizada sin declaración previa.", ctx)
            return None
        return symbol.type_name

    def visitParenExpr(self, ctx: WhileLangParser.ParenExprContext):
        return self.visit(ctx.expr())

    def visitAddExpr(self, ctx: WhileLangParser.AddExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: operación aritmética entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'int'

    def visitSubExpr(self, ctx: WhileLangParser.SubExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: operación aritmética entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'int'

    def visitMulExpr(self, ctx: WhileLangParser.MulExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: operación aritmética entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'int'

    def visitDivExpr(self, ctx: WhileLangParser.DivExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: operación aritmética entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'int'

    def visitLessThanExpr(self, ctx: WhileLangParser.LessThanExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: comparación '<' entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitGreaterThanExpr(self, ctx: WhileLangParser.GreaterThanExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: comparación '>' entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitLessEqualExpr(self, ctx: WhileLangParser.LessEqualExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: comparación '<=' entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitGreaterEqualExpr(self, ctx: WhileLangParser.GreaterEqualExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'int' or right_type != 'int':
            self._report(
                f"Error semántico: comparación '>=' entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitEqualityExpr(self, ctx: WhileLangParser.EqualityExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != right_type:
            self._report(
                f"Error semántico: comparación de igualdad entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitInequalityExpr(self, ctx: WhileLangParser.InequalityExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != right_type:
            self._report(
                f"Error semántico: comparación de desigualdad entre tipos incompatibles: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitLogicalAndExpr(self, ctx: WhileLangParser.LogicalAndExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'bool' or right_type != 'bool':
            self._report(
                f"Error semántico: operador lógico '&&' entre tipos no booleanos: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitLogicalOrExpr(self, ctx: WhileLangParser.LogicalOrExprContext):
        left_type = self.visit(ctx.expr(0))
        right_type = self.visit(ctx.expr(1))
        if left_type != 'bool' or right_type != 'bool':
            self._report(
                f"Error semántico: operador lógico '||' entre tipos no booleanos: {left_type} y {right_type}.",
                ctx,
            )
            return None
        return 'bool'

    def visitChildren(self, node):
        result = None
        for child in node.getChildren():
            if hasattr(child, 'accept'):
                result = child.accept(self)
        return result
