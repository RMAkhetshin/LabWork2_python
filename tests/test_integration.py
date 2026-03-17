"""Интеграционные тесты для проверки взаимодействия команд"""

import pytest
import tempfile
from pathlib import Path

from application.shell import Shell
from core.context import ShellContext
from interface_adapters.command.mkdir import Mkdir
from interface_adapters.command.cd import CdCommand
from interface_adapters.command.pwd import PwdCommand
from interface_adapters.command.ls import Ls
from interface_adapters.command.cat import CatCommand
from interface_adapters.command.cp import Cp
from interface_adapters.command.mv import Mv
from interface_adapters.command.rm import Rm
from interface_adapters.history_repository import History
from interface_adapters.undo_repository import UndoRepository as UndoRepositoryImpl


@pytest.fixture
def shell_with_commands(test_directory):
    """Создает shell со всеми основными командами"""
    shell_context = ShellContext(current_dir=str(test_directory), home_dir=str(test_directory), username='testuser')
    history = History()
    undo_storage = UndoRepositoryImpl()
    
    commands = {
        'mkdir': Mkdir(),
        'cd': CdCommand(),
        'pwd': PwdCommand(),
        'ls': Ls(),
        'cat': CatCommand(),
        'cp': Cp(),
        'mv': Mv(),
        'rm': Rm(str(test_directory / '.trash'))
    }
    
    return Shell(history, undo_storage, shell_context, commands)


def test_create_directory_and_navigate(shell_with_commands, test_directory):
    """Тест создания директории и навигации"""
    # Создаем директорию
    result = shell_with_commands.run('mkdir', ['testdir'], [])
    assert 'создано 1 директорий' in result
    assert (test_directory / 'testdir').is_dir()
    
    # Переходим в неё
    shell_with_commands.run('cd', ['testdir'], [])
    
    # Проверяем текущую директорию
    result = shell_with_commands.run('pwd', [], [])
    assert str(test_directory / 'testdir') == result


def test_create_file_and_copy(shell_with_commands, test_directory):
    """Тест создания файла и копирования"""
    # Создаем файл
    test_file = test_directory / 'test.txt'
    test_file.write_text('Hello, World!')
    
    # Копируем файл
    result = shell_with_commands.run('cp', ['test.txt', 'copy.txt'], [])
    assert 'скопирован' in result
    
    # Проверяем что оба файла существуют
    result = shell_with_commands.run('ls', ['.'], [])
    assert 'test.txt' in result
    assert 'copy.txt' in result
    
    # Проверяем содержимое скопированного файла
    result = shell_with_commands.run('cat', ['copy.txt'], [])
    assert result == 'Hello, World!'


def test_move_and_list(shell_with_commands, test_directory):
    """Тест перемещения файла и просмотра директории"""
    # Создаем файл и директорию
    test_file = test_directory / 'test.txt'
    test_file.write_text('test content')
    (test_directory / 'subdir').mkdir()
    
    # Перемещаем файл в директорию
    result = shell_with_commands.run('mv', ['test.txt', 'subdir'], [])
    assert 'test.txt' in result
    
    # Проверяем что файл переместился
    result = shell_with_commands.run('ls', ['subdir'], [])
    assert 'test.txt' in result
    
    # Проверяем что в корне файла нет
    result = shell_with_commands.run('ls', ['.'], [])
    assert 'test.txt' not in result or 'subdir/test.txt' in result


def test_remove_with_confirmation(shell_with_commands, test_directory):
    """Тест удаления файла"""
    # Создаем файл
    test_file = test_directory / 'test.txt'
    test_file.write_text('test content')
    
    # Удаляем файл с флагом -y (без подтверждения)
    result = shell_with_commands.run('rm', ['test.txt'], ['-y'])
    assert 'удалено 1 объектов' in result
    
    # Проверяем что файл удален
    assert not test_file.exists()


def test_complex_workflow(shell_with_commands, test_directory):
    """Тест сложного рабочего процесса"""
    # 1. Создаем структуру директорий
    shell_with_commands.run('mkdir', ['project'], [])
    shell_with_commands.run('mkdir', ['project/src'], ['-p'])
    shell_with_commands.run('mkdir', ['project/tests'], ['-p'])
    
    # 2. Создаем файлы
    (test_directory / 'project' / 'src' / 'main.py').write_text('print("Hello")')
    (test_directory / 'project' / 'README.md').write_text('# Project')
    
    # 3. Переходим в проект
    shell_with_commands.run('cd', ['project'], [])
    
    # 4. Проверяем структуру
    result = shell_with_commands.run('ls', ['.'], [])
    assert 'src/' in result
    assert 'tests/' in result
    assert 'README.md' in result
    
    # 5. Копируем файл
    shell_with_commands.run('cp', ['README.md', 'tests/'], [])
    
    # 6. Проверяем что файл скопировался
    result = shell_with_commands.run('ls', ['tests'], [])
    assert 'README.md' in result