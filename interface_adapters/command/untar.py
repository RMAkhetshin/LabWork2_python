import tarfile
from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from interface_adapters.command.path_utils import resolve_absolute_path


class Untar:
    name = 'untar'
    description = 'Распаковывает .tar.gz/.tgz: untar <archive.tar.gz|.tgz> [dest_dir]'

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        if len(args) < 1 or len(args) > 2:
            raise InputValidationError('untar требует 1-2 аргумента: untar <archive.tar.gz> [dest_dir]')

        archive_path = resolve_absolute_path(args[0], ctx)
        if not archive_path.is_file():
            raise InputValidationError(f'Архив не найден: {args[0]}')

        if not (args[0].endswith('.tar.gz') or args[0].endswith('.tgz')):
            raise InputValidationError('Поддерживаются только .tar.gz или .tgz')

        # определение директории распаковки
        dest_dir = resolve_absolute_path(args[1], ctx) if len(args) == 2 else Path(ctx.current_dir)
        dest_dir.mkdir(parents=True, exist_ok=True)

        with tarfile.open(str(archive_path), 'r:gz') as tf:
            # Используем безопасную распаковку для Python 3.14+
            tf.extractall(str(dest_dir), filter='data')

        return f'untar: архив распакован в {dest_dir}'