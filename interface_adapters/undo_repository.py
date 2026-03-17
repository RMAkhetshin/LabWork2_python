from typing import Sequence

from core.undo import UndoAction


class UndoRepository:
    def __init__(self) -> None:
        self._history: list[Sequence[UndoAction]] = []

    def add(self, record: Sequence[UndoAction]) -> None:
        """Добавить одну пачку UndoAction (один или несколько)"""
        self._history.append(record)

    def pop(self) -> Sequence[UndoAction] | None:
        """Извлечь последнюю пачку UndoAction (undo-операцию), вернуть или None"""
        if not self._history:
            return None
        return self._history.pop()

    def last(self) -> Sequence[UndoAction] | None:
        """Получить последнюю пачку UndoAction без удаления"""
        if not self._history:
            return None
        return self._history[-1]

    def clear(self) -> None:
        """Очистить весь стек undo"""
        self._history.clear()

    def all(self) -> list[Sequence[UndoAction]]:
        """Получить весь стек undo"""
        return self._history
