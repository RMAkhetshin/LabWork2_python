import tarfile
from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from interface_adapters.command.path_utils import resolve_absolute_path


class Tar:
    name = 'tar'
    description = 'Архивирует в .tar.gz: tar [-r] <source...> <archive.tar.gz|.tgz>'

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        if len(args) != 2:
            raise InputValidationError('tar требует два аргумента: tar <source> <archive.tar.gz>')

        src_path = resolve_absolute_path(args[0], ctx)
        archive_path = resolve_absolute_path(args[1], ctx)

        if not src_path.exists():
            raise InputValidationError(f'Источник не найден: {args[0]}')

        if not (args[1].endswith('.tar.gz') or args[1].endswith('.tgz')):
            raise InputValidationError('Архив должен иметь расширение .tar.gz или .tgz')

        with tarfile.open(str(archive_path), 'w:gz') as tf:
            if src_path.is_file():
                tf.add(str(src_path), arcname=src_path.name)
                return f'tar: файл {src_path.name} заархивирован'
            elif src_path.is_dir():
                if '-r' not in flags:
                    raise InputValidationError('Для архивации директории нужен флаг -r')
                tf.add(str(src_path), arcname=src_path.name)
                return f'tar: директория {src_path.name} заархивирована'

        return 'tar: архив создан'
