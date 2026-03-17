from dataclasses import dataclass
from typing import Literal, Protocol, Sequence, runtime_checkable


@dataclass(frozen=True)
class UndoAction:
    operation_type: Literal['mv', 'cp', 'rm']
    source_path: str
    target_path: str
    replace_existing: bool = False
    backup_path: str | None = None


@runtime_checkable
class ReversibleCommand(Protocol):
    def undo(self) -> Sequence[UndoAction]:
        pass
