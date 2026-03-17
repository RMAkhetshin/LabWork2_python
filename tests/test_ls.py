import pytest
from pathlib import Path

from core.errors import ShellError


def test_ls_current_directory(ls_command, shell_context, test_directory):
    """Тест команды ls для текущей директории"""
    # Создаем тестовые файлы
    (test_directory / 'file1.txt').write_text('test')
    (test_directory / 'file2.txt').write_text('test')
    (test_directory / 'subdir').mkdir()
    
    result = ls_command.execute(['.'], [], shell_context)
    
    assert 'file1.txt' in result
    assert 'file2.txt' in result
    assert 'subdir/' in result


def test_ls_empty_directory(ls_command, shell_context, test_directory):
    """Тест команды ls для пустой директории"""
    result = ls_command.execute(['.'], [], shell_context)
    assert result == ''


def test_ls_nonexistent_path(ls_command, shell_context):
    """Тест команды ls для несуществующего пути"""
    with pytest.raises(ShellError):
        ls_command.execute(['nonexistent'], [], shell_context)


def test_ls_with_long_flag(ls_command, shell_context, test_directory):
    """Тест команды ls с флагом -l"""
    (test_directory / 'test.txt').write_text('hello')
    
    result = ls_command.execute(['.'], ['-l'], shell_context)
    
    assert 'test.txt' in result
    assert len(result.split('\n')[0].split()) >= 4  # проверяем что есть дополнительная информация