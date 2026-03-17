from core.context import ShellContext


class PwdCommand:
    name = 'pwd'
    description = 'Отображать текущую рабочую директорию'

    def execute(self, arguments: list[str], options: list[str], shell_ctx: ShellContext) -> str:
        return shell_ctx.current_dir
