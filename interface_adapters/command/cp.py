import shutil
from pathlib import Path

from core.context import ShellContext
from core.errors import InputValidationError
from core.undo import UndoAction
from interface_adapters.command.path_utils import resolve_absolute_path


class Cp:
    name = 'cp'
    description = 'Копирует файлы и директории: cp [-r] <source> <dest>'
    
    def __init__(self) -> None:
        self._undo_records: list[UndoAction] = []

    def undo(self) -> list[UndoAction]:
        return self._undo_records.copy()

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        self._undo_records.clear()
        
        if len(args) != 2:
            raise InputValidationError('cp требует ровно два аргумента: cp <source> <dest>')

        src_path = resolve_absolute_path(args[0], ctx)
        dst_path = resolve_absolute_path(args[1], ctx)
        recursive = '-r' in flags

        if not src_path.exists():
            raise InputValidationError(f'Источник не найден: {args[0]}')

        # копирование файла
        if src_path.is_file():
            if dst_path.is_dir():
                dst_path = dst_path / src_path.name
            shutil.copy2(str(src_path), str(dst_path))
            self._undo_records.append(UndoAction(
                operation_type='cp', source_path=str(src_path), target_path=str(dst_path)
            ))
            return 'cp: файл скопирован'

        # копирование директории
        if src_path.is_dir():
            if not recursive:
                raise InputValidationError('Для копирования директории нужен флаг -r')
            
            if dst_path.exists():
                raise InputValidationError('Целевая директория уже существует')
                
            shutil.copytree(str(src_path), str(dst_path))
            self._undo_records.append(UndoAction(
                operation_type='cp', source_path=str(src_path), target_path=str(dst_path)
            ))
            return 'cp: директория скопирована'

        raise InputValidationError('Неизвестный тип файла')
