from typing import Protocol, Sequence

from core.undo import UndoAction


class HistoryRepository(Protocol):
    def add(self, name: str, args: list[str], flags: list[str]) -> None:
        """Добавляет команду в историю"""
        raise NotImplementedError

    def last(self, n: int) -> list[str]:
        """Возвращает последние n команд"""
        raise NotImplementedError

    def all(self) -> list[str]:
        """Возвращает все последние команды"""
        raise NotImplementedError

    def clear(self) -> None:
        """Очищает историю команд"""
        raise NotImplementedError


class UndoRepository(Protocol):
    def add(self, record: Sequence[UndoAction]) -> None:
        """Добавить одну или несколько UndoAction в стек истории undo"""
        raise NotImplementedError

    def pop(self) -> Sequence[UndoAction] | None:
        """Извлечь последнюю пачку UndoAction для отката"""
        raise NotImplementedError

    def last(self) -> Sequence[UndoAction] | None:
        """Получить последнюю пачку UndoAction без удаления"""
        raise NotImplementedError

    def clear(self) -> None:
        """Очистить всю историю undo"""
        raise NotImplementedError

    def all(self) -> list[Sequence[UndoAction]]:
        """Получить весь стек undo, для истории или сериализации"""
        raise NotImplementedError
