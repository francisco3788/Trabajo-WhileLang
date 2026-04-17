class Symbol:
    def __init__(self, name: str, type_name: str):
        self.name = name
        self.type_name = type_name

    def __repr__(self) -> str:
        return f"Symbol(name={self.name}, type={self.type_name})"


class Scope:
    def __init__(self, parent: 'Scope' = None):
        self.parent = parent
        self.symbols: dict[str, Symbol] = {}

    def define(self, symbol: Symbol) -> None:
        self.symbols[symbol.name] = symbol

    def resolve(self, name: str) -> Symbol | None:
        symbol = self.symbols.get(name)
        if symbol is not None:
            return symbol
        if self.parent is not None:
            return self.parent.resolve(name)
        return None

    def exists_in_current_scope(self, name: str) -> bool:
        return name in self.symbols


class SymbolTable:
    def __init__(self):
        self.global_scope = Scope()
        self.current_scope = self.global_scope

    def push_scope(self) -> None:
        self.current_scope = Scope(parent=self.current_scope)

    def pop_scope(self) -> None:
        if self.current_scope.parent is None:
            raise RuntimeError("No se puede cerrar el scope global")
        self.current_scope = self.current_scope.parent

    def define(self, name: str, type_name: str) -> None:
        self.current_scope.define(Symbol(name, type_name))

    def resolve(self, name: str) -> Symbol | None:
        return self.current_scope.resolve(name)

    def exists_in_current_scope(self, name: str) -> bool:
        return self.current_scope.exists_in_current_scope(name)
