import shutil
from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from core.undo import UndoAction
from interface_adapters.command.path_utils import resolve_absolute_path


class Mv:
    name = 'mv'
    description = 'Перемещает файл или директорию: mv <source> <dest>'
    
    def __init__(self) -> None:
        self._undo_records: list[UndoAction] = []

    def undo(self) -> list[UndoAction]:
        return self._undo_records.copy()

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        self._undo_records.clear()
        
        if len(args) != 2:
            raise InputValidationError('mv требует ровно два аргумента: mv <source> <dest>')

        src_path = resolve_absolute_path(args[0], ctx)
        dst_path = resolve_absolute_path(args[1], ctx)

        if not src_path.exists():
            raise InputValidationError(f'Источник не найден: {args[0]}')

        # если цель - директория, перемещаем внутрь неё
        if dst_path.is_dir():
            dst_path = dst_path / src_path.name

        if dst_path.exists():
            raise InputValidationError('Целевой файл уже существует')

        # создаем родительские директории если нужно
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        
        # перемещаем
        shutil.move(str(src_path), str(dst_path))
        
        self._undo_records.append(UndoAction(
            operation_type='mv', source_path=str(dst_path), target_path=str(src_path)
        ))
        
        return f'mv: {args[0]} -> {dst_path.name}'
