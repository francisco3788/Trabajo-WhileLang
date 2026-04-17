class SemanticError(Exception):
    def __init__(self, message: str, line: int = None, column: int = None):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(self.message)

    def __str__(self) -> str:
        location = ''
        if self.line is not None and self.column is not None:
            location = f'[{self.line}:{self.column}] '
        return f'{location}{self.message}'
