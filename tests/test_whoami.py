def test_whoami_returns_username(whoami_command, shell_context):
    """Тест команды whoami - должна возвращать имя пользователя"""
    result = whoami_command.execute([], [], shell_context)
    assert result == shell_context.username


def test_whoami_ignores_arguments(whoami_command, shell_context):
    """Тест команды whoami - должна игнорировать аргументы"""
    result = whoami_command.execute(['some', 'args'], [], shell_context)
    assert result == shell_context.username


def test_whoami_ignores_flags(whoami_command, shell_context):
    """Тест команды whoami - должна игнорировать флаги"""
    result = whoami_command.execute([], ['-l', '-a'], shell_context)
    assert result == shell_context.username