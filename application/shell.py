from core.command import Command
from core.context import ShellContext
from core.errors import UnknownCommandError, ShellError
from core.undo import ReversibleCommand
from application.interface import HistoryRepository, UndoRepository


class Shell:
    def __init__(
        self,
        history: HistoryRepository,
        undo_repo: UndoRepository,
        context: ShellContext,
        commands: dict[str, Command],
    ):
        self._history_repo = history
        self._undo_repo = undo_repo
        self._context = context
        self._commands = commands

    @property
    def user(self) -> str:
        return self._context.username

    @property
    def pwd(self) -> str:
        return self._context.current_dir

    def run(self, name: str, args: list[str], flags: list[str]) -> str:
        cmd = self._commands.get(name)
        if not cmd:
            raise UnknownCommandError(f'Команда {name} не найдена')
        if '-h' in flags:
            res = cmd.description
        else:
            error = None
            try:
                res = cmd.execute(args, flags, self._context)
            except ShellError as e:
                error = e
            if error is not None:
                raise error
            if isinstance(cmd, ReversibleCommand) and (u := cmd.undo()):
                self._undo_repo.add(u)
        self._history_repo.add(name, args, flags)
        return res
