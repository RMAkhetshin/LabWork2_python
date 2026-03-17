from core.context import ShellContext


class ExitCommand:
    name = 'exit'
    description = 'Выйти из интерактивной оболочки'

    def execute(self, arguments: list[str], options: list[str], shell_ctx: ShellContext) -> str:
        raise EOFError
