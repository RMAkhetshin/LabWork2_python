def test_pwd_returns_current_directory(pwd_command, shell_context):
    """Тест команды pwd - должна возвращать текущую директорию"""
    result = pwd_command.execute([], [], shell_context)
    assert result == shell_context.current_dir


def test_pwd_ignores_arguments(pwd_command, shell_context):
    """Тест команды pwd - должна игнорировать аргументы"""
    result = pwd_command.execute(['some', 'args'], [], shell_context)
    assert result == shell_context.current_dir


def test_pwd_ignores_flags(pwd_command, shell_context):
    """Тест команды pwd - должна игнорировать флаги"""
    result = pwd_command.execute([], ['-l', '-a'], shell_context)
    assert result == shell_context.current_dir