import shutil
import zipfile
from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from interface_adapters.command.path_utils import resolve_absolute_path


class Unzip:
    name = 'unzip'
    description = 'Распаковывает архив: unzip <archive.zip> [dest_dir]'

    def _validate_args(self, args: list[str]) -> None:
        if len(args) < 1 or len(args) > 2:
            raise InputValidationError('unzip принимает 1 или 2 аргумента: unzip -h')

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        if len(args) < 1 or len(args) > 2:
            raise InputValidationError('unzip требует 1-2 аргумента: unzip <archive.zip> [dest_dir]')

        archive_path = resolve_absolute_path(args[0], ctx)
        if not archive_path.is_file():
            raise InputValidationError(f'Архив не найден: {args[0]}')

        # определение директории распаковки
        dest_dir = resolve_absolute_path(args[1], ctx) if len(args) == 2 else Path(ctx.current_dir)
        dest_dir.mkdir(parents=True, exist_ok=True)

        with zipfile.ZipFile(str(archive_path), 'r') as zip_file:
            zip_file.extractall(str(dest_dir))

        return f'unzip: архив распакован в {dest_dir}'
