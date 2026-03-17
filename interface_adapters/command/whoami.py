from core.context import ShellContext


class WhoAmICommand:
    name = 'whoami'
    description = 'Отображать действующий идентификатор пользователя'

    def execute(self, arguments: list[str], options: list[str], shell_ctx: ShellContext) -> str:
        return shell_ctx.username
