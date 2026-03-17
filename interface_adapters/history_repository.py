class History:
    def __init__(self) -> None:
        self._history: list[str] = []

    def add(self, name: str, args: list[str], flags: list[str]) -> None:
        """Добавляет команду в историю"""
        cmd_parts = [name]
        if flags:
            cmd_parts.extend(flags)
        if args:
            cmd_parts.extend(args)
        self._history.append(' '.join(cmd_parts))

    def last(self, n: int) -> list[str]:
        """Возвращает последние n команд"""
        return self._history[-n:]

    def all(self) -> list[str]:
        """Возвращает последние n команд"""
        return self._history

    def clear(self) -> None:
        """Очищает историю команд"""
        self._history.clear()
