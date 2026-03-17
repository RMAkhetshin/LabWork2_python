import pytest

from core.errors import InputValidationError


def test_history_shows_all_commands(history_cmd, shell_context, test_directory):
    """Тест показа всей истории команд"""
    # Добавляем несколько команд в историю
    history_cmd._history_repo.add('pwd', [], [])
    history_cmd._history_repo.add('ls', ['.'], [])
    history_cmd._history_repo.add('cd', ['test'], [])
    
    result = history_cmd.execute([], [], shell_context)
    
    assert 'pwd' in result
    assert 'ls .' in result
    assert 'cd test' in result


def test_history_shows_last_n_commands(history_cmd, shell_context, test_directory):
    """Тест показа последних n команд"""
    # Добавляем команды в историю
    history_cmd._history_repo.add('pwd', [], [])
    history_cmd._history_repo.add('ls', ['.'], [])
    history_cmd._history_repo.add('cd', ['test'], [])
    
    result = history_cmd.execute(['2'], [], shell_context)
    
    # Должны показаться только последние 2 команды
    lines = result.split('\n')
    assert len(lines) == 2
    assert 'ls .' in result
    assert 'cd test' in result
    assert 'pwd' not in result


def test_history_empty(history_cmd, shell_context):
    """Тест пустой истории"""
    result = history_cmd.execute([], [], shell_context)
    assert result == ''


def test_history_invalid_argument(history_cmd, shell_context):
    """Тест неправильного количества аргументов"""
    with pytest.raises(InputValidationError):
        history_cmd.execute(['2', '3'], [], shell_context)


@pytest.fixture
def history_cmd():
    from interface_adapters.command.history import History
    from interface_adapters.history_repository import History as HistoryRepo
    
    history_repo = HistoryRepo()
    return History(history_repo)