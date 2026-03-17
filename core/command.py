from typing import Protocol

from core.context import ShellContext


class Command(Protocol):
    name: str
    description: str
    
    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        """Выполнение команды, выбрасывает ShellError при ошибке"""
        pass
