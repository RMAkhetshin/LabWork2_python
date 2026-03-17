import pytest
import tempfile
from pathlib import Path

from application.shell import Shell
from core.context import ShellContext
from core.errors import UnknownCommandError, InputValidationError
from interface_adapters.command.pwd import PwdCommand
from interface_adapters.command.ls import Ls
from interface_adapters.command.mkdir import Mkdir
from interface_adapters.history_repository import History
from interface_adapters.undo_repository import UndoRepository as UndoRepositoryImpl


def test_shell_executes_command():
    """Тест выполнения команды через shell"""
    with tempfile.TemporaryDirectory() as test_directory:
        shell_context = ShellContext(current_dir=test_directory, home_dir=test_directory, username='testuser')
        history = History()
        undo_storage = UndoRepositoryImpl()
        commands = {
            'pwd': PwdCommand(),
            'ls': Ls(),
            'mkdir': Mkdir()
        }
        
        shell = Shell(history, undo_storage, shell_context, commands)
        
        result = shell.run('pwd', [], [])
        assert result == test_directory


def test_shell_unknown_command():
    """Тест выполнения неизвестной команды"""
    with tempfile.TemporaryDirectory() as test_directory:
        shell_context = ShellContext(current_dir=test_directory, home_dir=test_directory, username='testuser')
        history = History()
        undo_storage = UndoRepositoryImpl()
        commands = {'pwd': PwdCommand()}
        
        shell = Shell(history, undo_storage, shell_context, commands)
        
        with pytest.raises(UnknownCommandError):
            shell.run('unknown', [], [])


def test_shell_help_flag():
    """Тест флага помощи"""
    with tempfile.TemporaryDirectory() as test_directory:
        shell_context = ShellContext(current_dir=test_directory, home_dir=test_directory, username='testuser')
        history = History()
        undo_storage = UndoRepositoryImpl()
        commands = {'pwd': PwdCommand()}
        
        shell = Shell(history, undo_storage, shell_context, commands)
        
        result = shell.run('pwd', [], ['-h'])
        assert result == 'Отображать текущую рабочую директорию'


def test_shell_adds_to_history():
    """Тест добавления команд в историю"""
    with tempfile.TemporaryDirectory() as test_directory:
        shell_context = ShellContext(current_dir=test_directory, home_dir=test_directory, username='testuser')
        history = History()
        undo_storage = UndoRepositoryImpl()
        commands = {'pwd': PwdCommand()}
        
        shell = Shell(history, undo_storage, shell_context, commands)
        
        shell.run('pwd', [], [])
        shell.run('pwd', ['arg'], ['-f'])
        
        history_list = history.all()
        assert len(history_list) == 2
        assert 'pwd' == history_list[0]
        assert 'pwd -f arg' == history_list[1]


def test_shell_properties():
    """Тест свойств shell"""
    with tempfile.TemporaryDirectory() as test_directory:
        shell_context = ShellContext(current_dir=test_directory, home_dir=test_directory, username='testuser')
        history = History()
        undo_storage = UndoRepositoryImpl()
        commands = {}
        
        shell = Shell(history, undo_storage, shell_context, commands)
        
        assert shell.user == 'testuser'
        assert shell.pwd == test_directory