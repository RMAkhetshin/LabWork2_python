from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from core.undo import UndoAction
from interface_adapters.command.path_utils import resolve_absolute_path


class Mkdir:
    name = 'mkdir'
    description = 'Создаёт директорию: mkdir [-p] <path...>'
    
    def __init__(self) -> None:
        self._undo_records: list[UndoAction] = []

    def undo(self) -> list[UndoAction]:
        return self._undo_records.copy()

    def _validate_args(self, args: list[str]) -> None:
        if len(args) < 1:
            raise InputValidationError('mkdir требует как минимум один аргумент: mkdir -h')

    def _has_parents_flag(self, flags: list[str]) -> bool:
        return ('-p' in flags) or ('--parents' in flags)

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        self._undo_records.clear()
        
        if len(args) < 1:
            raise InputValidationError('mkdir требует как минимум один аргумент')

        allow_parents = '-p' in flags
        created_count = 0

        for arg in args:
            path = resolve_absolute_path(arg, ctx)

            if path.exists():
                if path.is_file():
                    raise InputValidationError(f'Файл уже существует: {path}')
                continue  # директория уже существует

            try:
                path.mkdir(parents=allow_parents, exist_ok=False)
                self._undo_records.append(UndoAction(
                    operation_type='cp', source_path=str(path), target_path=str(path)
                ))
                created_count += 1
            except FileNotFoundError:
                raise InputValidationError(f'Родительская директория не существует: {path.parent}')

        return f'mkdir: создано {created_count} директорий'
