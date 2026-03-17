import os
import zipfile
from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from interface_adapters.command.path_utils import resolve_absolute_path


class Zip:
    name = 'zip'
    description = 'Архивирует файлы и директории (директории только с -r): zip [-r] <source...> <archive.zip>'

    def _validate_args(self, args: list[str]) -> None:
        if len(args) < 2:
            raise InputValidationError('zip требует минимум два аргумента: zip -h')

    def _is_recursive(self, flags: list[str]) -> bool:
        return ('-r' in flags) or ('-R' in flags) or ('--recursive' in flags)

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        if len(args) != 2:
            raise InputValidationError('zip требует два аргумента: zip <source> <archive.zip>')

        src_path = resolve_absolute_path(args[0], ctx)
        archive_path = resolve_absolute_path(args[1], ctx)

        if not src_path.exists():
            raise InputValidationError(f'Источник не найден: {args[0]}')

        if not args[1].endswith('.zip'):
            raise InputValidationError('Архив должен иметь расширение .zip')

        with zipfile.ZipFile(str(archive_path), 'w', zipfile.ZIP_DEFLATED) as zf:
            if src_path.is_file():
                zf.write(str(src_path), src_path.name)
                return f'zip: файл {src_path.name} заархивирован'
            elif src_path.is_dir():
                if '-r' not in flags:
                    raise InputValidationError('Для архивации директории нужен флаг -r')
                for file_path in src_path.rglob('*'):
                    if file_path.is_file():
                        zf.write(str(file_path), str(file_path.relative_to(src_path.parent)))
                return f'zip: директория {src_path.name} заархивирована'

        return 'zip: архив создан'
