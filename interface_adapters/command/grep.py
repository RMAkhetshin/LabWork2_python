from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from interface_adapters.command.path_utils import resolve_absolute_path


class Grep:
    name = 'grep'
    description = 'Поиск строк по подстроке: grep [-i] <pattern> <file>'

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        if len(args) != 2:
            raise InputValidationError('grep требует два аргумента: grep <pattern> <file>')

        pattern = args[0]
        file_path = resolve_absolute_path(args[1], ctx)
        ignore_case = '-i' in flags

        if not file_path.is_file():
            raise InputValidationError(f'Файл не найден: {args[1]}')

        if ignore_case:
            pattern = pattern.lower()

        lines_out = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for idx, line in enumerate(f, start=1):
                    search_line = line.lower() if ignore_case else line
                    if pattern in search_line:
                        lines_out.append(f'{file_path.name}:{idx}:{line.rstrip()}')
        except UnicodeDecodeError:
            raise InputValidationError('Файл не в кодировке UTF-8')

        return '\n'.join(lines_out) if lines_out else 'Совпадений не найдено'