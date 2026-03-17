import pytest
from unittest.mock import patch

from core.errors import InputValidationError


def test_rm_removes_file_with_confirmation(rm_command, shell_context, test_directory):
    """Тест удаления файла с подтверждением"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('test content')
    
    with patch('builtins.input', return_value='y'):
        result = rm_command.execute(['test.txt'], [], shell_context)
    
    assert not test_file.exists()
    assert 'удалено 1 объектов' in result


def test_rm_removes_file_without_confirmation_with_y_flag(rm_command, shell_context, test_directory):
    """Тест удаления файла без подтверждения с флагом -y"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('test content')
    
    result = rm_command.execute(['test.txt'], ['-y'], shell_context)
    
    assert not test_file.exists()
    assert 'удалено 1 объектов' in result


def test_rm_removes_directory_with_r_flag(rm_command, shell_context, test_directory):
    """Тест удаления директории с флагом -r"""
    test_dir = test_directory / 'testdir'
    test_dir.mkdir()
    (test_dir / 'file.txt').write_text('content')
    
    with patch('builtins.input', return_value='y'):
        result = rm_command.execute(['testdir'], ['-r', '-y'], shell_context)
    
    assert not test_dir.exists()


def test_rm_directory_without_r_flag_fails(rm_command, shell_context, test_directory):
    """Тест что удаление директории без -r не работает"""
    test_dir = test_directory / 'testdir'
    test_dir.mkdir()
    
    with pytest.raises(InputValidationError):
        rm_command.execute(['testdir'], [], shell_context)


def test_rm_no_arguments(rm_command, shell_context):
    """Тест что rm требует аргументы"""
    with pytest.raises(InputValidationError):
        rm_command.execute([], [], shell_context)


def test_rm_nonexistent_file(rm_command, shell_context):
    """Тест удаления несуществующего файла"""
    with pytest.raises(InputValidationError):
        rm_command.execute(['nonexistent.txt'], ['-y'], shell_context)


def test_rm_cancellation(rm_command, shell_context, test_directory):
    """Тест отмены удаления"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('test content')
    
    with patch('builtins.input', return_value='n'):
        result = rm_command.execute(['test.txt'], [], shell_context)
    
    assert test_file.exists()  # файл должен остаться
    assert 'удалено 0 объектов' in result