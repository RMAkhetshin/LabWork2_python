from core.context import ShellContext
from core.errors import InputValidationError
from interface_adapters.command.path_utils import resolve_absolute_path


class CdCommand:
    name = 'cd'
    description = 'Меняет директорию, cd <path>'

    def _validate_args(self, arguments: list[str]) -> None:
        if len(arguments) > 1:
            raise InputValidationError('Команада cd принимает ровно один аргумент: cd -h')

    def execute(self, arguments: list[str], options: list[str], shell_ctx: ShellContext) -> str:
        self._validate_args(arguments)
        destination = arguments[0] if arguments else '~'
        resolved_path = resolve_absolute_path(destination, shell_ctx)
        if not resolved_path.is_dir():
            raise InputValidationError(f'Это не директория {destination}')
        shell_ctx.current_dir = str(resolved_path)
        return ''
