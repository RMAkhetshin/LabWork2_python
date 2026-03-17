from core.context import ShellContext
from core.errors import InputValidationError
from application.interface import HistoryRepository


class History:
    name = 'history'
    description = 'Выводит последние n коммнад, history <n>'
    
    def __init__(self, history_repo: HistoryRepository) -> None:
        self._history_repo = history_repo

    def _validate_args(self, args: list[str]) -> None:
        if len(args) > 1:
            raise InputValidationError('history принимает ровно один аргумент: history -h')

    def execute(self, args: list[str], flags: list[str], ctx: ShellContext) -> str:
        self._validate_args(args)
        if len(args) == 0:
            return '\n'.join(self._history_repo.all())

        if not args[0].isdigit():
            raise InputValidationError('аргумент должен быть числом')
        return '\n'.join(self._history_repo.last(int(args[0])))
