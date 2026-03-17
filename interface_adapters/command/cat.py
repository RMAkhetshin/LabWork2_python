from core.context import ShellContext
from core.errors import ShellError, InputValidationError
from interface_adapters.command.path_utils import resolve_absolute_path


class CatCommand:
    name = 'cat'
    description = 'Выводит файлы: cat <path...>'

    def _check_arguments(self, arguments: list[str]) -> None:
        if len(arguments) < 1:
            raise InputValidationError('cat требует как минимум один аргумента: cat -h')

    def execute(self, arguments: list[str], options: list[str], shell_ctx: ShellContext) -> str:
        self._check_arguments(arguments)

        file_contents: list[str] = []
        for file_path in arguments:
            target_file = resolve_absolute_path(file_path, shell_ctx)
            if not target_file.is_file():
                raise ShellError(f'{target_file} не файл')
            try:
                file_contents.append(target_file.read_text(encoding='utf-8').strip())
            except UnicodeDecodeError:
                raise ShellError(f'{target_file} файл не в кодировке utf-8')
        return '\n'.join(file_contents)
