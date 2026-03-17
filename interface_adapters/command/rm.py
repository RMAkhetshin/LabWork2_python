import shutil
import uuid
from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from core.undo import UndoAction
from interface_adapters.command.path_utils import resolve_absolute_path


class Rm:
    name = 'rm'
    description = 'Удаляет файлы и директории (директории только с -r): rm [-r] [-y] <path...>'
    
    def __init__(self, trash_dir: Path | str) -> None:
        self._undo_records: list[UndoAction] = []
        self._trash_dir = Path(trash_dir)

    def undo(self) -> list[UndoAction]:
        return self._undo_records.copy()[::-1]

    def _validate_args(self, args: list[str]) -> None:
        if len(args) < 1:
            raise InputValidationError('rm требует как минимум один аргумент: rm -h')

    def _check_protection(self, target: Path, ctx: ShellContext) -> None:
        # простая проверка - не удаляем корневые директории
        if str(target.resolve()) in ['C:\\', '/', '/home', '/usr', '/var']:
            raise InputValidationError(f'Нельзя удалять системную директорию: {target}')

    def _is_recursive(self, flags: list[str]) -> bool:
        return ('-r' in flags) or ('-R' in flags) or ('--recursive' in flags)

    def _ensure_trash(self) -> None:
        self._trash_dir.mkdir(parents=True, exist_ok=True)

    def _move_to_trash(self, path: Path) -> Path:
        # уникальное имя в trash
        suffix = f'.{uuid.uuid4().hex}'
        target = self._trash_dir / f'{path.name}{suffix}'
        final = shutil.move(str(path), str(target))
        return Path(final)

    def _record_undo(self, original: Path, backup: Path) -> None:
        self._undo_records.append(
            UndoAction(
                operation_type='rm',
                source_path=str(original),
                target_path=str(backup),
                replace_existing=False,
                backup_path=None,
            )
        )

    def _remove(self, path: Path) -> None:
        # перемещение в trash вместо удаления
        backup = self._move_to_trash(path)
        self._record_undo(path, backup)

    def _confirm(self, path: Path) -> bool:
        ans = input(f'Удалить {path}? [y/N]: ').strip().lower()
        return ans in ('y', 'yes')

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        self._undo_records.clear()
        self._validate_args(args)

        recursive = self._is_recursive(flags)
        skip_confirm = '-y' in flags
        self._ensure_trash()

        for arg in args:
            src = resolve_absolute_path(arg, ctx)
            self._check_protection(src, ctx)

            if not src.exists():
                raise InputValidationError(f'Путь не существует: {src}')

            # проверка флага -r для директорий
            if src.is_dir() and not recursive:
                raise InputValidationError('Для удаления директории нужен флаг -r')

            # подтверждение перед удалением
            if not skip_confirm and not self._confirm(src):
                continue

            # удаление файла или директории целиком
            self._remove(src)

        return f'rm: удалено {len(self._undo_records)} объектов'
