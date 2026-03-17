import pytest
from pathlib import Path

from core.errors import InputValidationError


def test_mkdir_creates_directory(mkdir_command, shell_context, test_directory):
    """Тест создания директории"""
    result = mkdir_command.execute(['testdir'], [], shell_context)
    
    assert (test_directory / 'testdir').is_dir()
    assert 'создано 1 директорий' in result


def test_mkdir_with_parents_flag(mkdir_command, shell_context, test_directory):
    """Тест создания директории с родительскими директориями"""
    result = mkdir_command.execute(['parent/child'], ['-p'], shell_context)
    
    assert (test_directory / 'parent' / 'child').is_dir()
    assert 'создано' in result


def test_mkdir_without_parents_flag_fails(mkdir_command, shell_context):
    """Тест что без флага -p нельзя создать вложенные директории"""
    with pytest.raises(InputValidationError):
        mkdir_command.execute(['parent/child'], [], shell_context)


def test_mkdir_no_arguments(mkdir_command, shell_context):
    """Тест что mkdir требует аргументы"""
    with pytest.raises(InputValidationError):
        mkdir_command.execute([], [], shell_context)


def test_mkdir_existing_directory(mkdir_command, shell_context, test_directory):
    """Тест создания уже существующей директории"""
    (test_directory / 'existing').mkdir()
    
    result = mkdir_command.execute(['existing'], [], shell_context)
    assert 'создано 0 директорий' in result