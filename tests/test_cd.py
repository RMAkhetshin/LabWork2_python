import pytest

from core.errors import InputValidationError


def test_cd_changes_directory(cd_command, shell_context, test_directory):
    """Тест смены директории"""
    subdir = test_directory / 'subdir'
    subdir.mkdir()
    
    result = cd_command.execute(['subdir'], [], shell_context)
    
    assert result == ''
    assert shell_context.current_dir == str(subdir)


def test_cd_to_home_directory(cd_command, shell_context):
    """Тест перехода в домашнюю директорию без аргументов"""
    original_pwd = shell_context.current_dir
    shell_context.current_dir = '/some/other/dir'  # меняем текущую директорию
    
    result = cd_command.execute([], [], shell_context)
    
    assert result == ''
    assert shell_context.current_dir == shell_context.home_dir


def test_cd_nonexistent_directory(cd_command, shell_context):
    """Тест перехода в несуществующую директорию"""
    with pytest.raises(InputValidationError):
        cd_command.execute(['nonexistent'], [], shell_context)


def test_cd_to_file_fails(cd_command, shell_context, test_directory):
    """Тест что нельзя перейти в файл"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('test')
    
    with pytest.raises(InputValidationError):
        cd_command.execute(['test.txt'], [], shell_context)


def test_cd_too_many_arguments(cd_command, shell_context):
    """Тест что cd принимает только один аргумент"""
    with pytest.raises(InputValidationError):
        cd_command.execute(['dir1', 'dir2'], [], shell_context)