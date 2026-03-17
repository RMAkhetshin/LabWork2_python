import shutil
from pathlib import Path

from core.context import ShellContext
from core.errors import ShellError
from application.interface import UndoRepository


class Undo:
    name = 'undo'
    description = 'Отменяет последнюю изменяющую команду (mv, cp, rm)'
    
    def __init__(self, undo_repo: UndoRepository) -> None:
        self._undo_repo = undo_repo

    def _ensure_parent(self, target: Path) -> None:
        target.parent.mkdir(parents=True, exist_ok=True)

    def _delete_path(self, p: Path) -> None:
        if p.is_dir():
            shutil.rmtree(p)
        elif p.exists():
            p.unlink()

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        records = self._undo_repo.pop()
        if records is None:
            raise ShellError('Нет отменяемых команд в истории')

        res_parts: list[str] = []
        for record in records:
            operation_type = record.operation_type
            if operation_type == 'rm':
                src = Path(record.source_path)
                dst = Path(record.target_path)
                self._ensure_parent(src)
                shutil.move(str(dst), str(src))
                res_parts.append(f'Восстановлен {record.source_path} из корзины')
                continue

            if operation_type == 'mv':
                src = Path(record.source_path)
                dst = Path(record.target_path)
                self._ensure_parent(src)
                shutil.move(str(dst), str(src))
                if record.replace_existing and record.backup_path is not None:
                    overwritten = Path(record.backup_path)
                    self._ensure_parent(dst)
                    shutil.move(str(overwritten), str(dst))
                    res_parts.append(
                        f'Откат: {record.target_path} -> {record.source_path},\nвосстановлен оригинал по {record.target_path}'
                    )
                    continue
                res_parts.append(f'Откат: {record.target_path} -> {record.source_path}')
                continue

            if operation_type == 'cp':
                dst = Path(record.target_path)
                if record.replace_existing and record.backup_path is not None:
                    overwritten = Path(record.backup_path)
                    self._ensure_parent(dst)
                    shutil.move(str(overwritten), str(dst))
                    res_parts.append(
                        f'Откат: восстановлен старый {record.target_path}; копия удалена'
                    )
                    continue
                self._delete_path(dst)
                res_parts.append(f'Откат: удалена скопированная копия {record.target_path}')
                continue

        return '\n'.join(res_parts)
