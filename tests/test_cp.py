import pytest

from core.errors import InputValidationError


def test_cp_copies_file(cp_command, shell_context, test_directory):
    """Тест копирования файла"""
    source = test_directory / 'source.txt'
    source.write_text('test content')
    
    result = cp_command.execute(['source.txt', 'dest.txt'], [], shell_context)
    
    dest = test_directory / 'dest.txt'
    assert dest.exists()
    assert dest.read_text() == 'test content'
    assert 'скопирован' in result


def test_cp_copies_file_to_directory(cp_command, shell_context, test_directory):
    """Тест копирования файла в директорию"""
    source = test_directory / 'source.txt'
    source.write_text('test content')
    dest_dir = test_directory / 'destdir'
    dest_dir.mkdir()
    
    result = cp_command.execute(['source.txt', 'destdir'], [], shell_context)
    
    dest_file = dest_dir / 'source.txt'
    assert dest_file.exists()
    assert dest_file.read_text() == 'test content'


def test_cp_copies_directory_with_r_flag(cp_command, shell_context, test_directory):
    """Тест копирования директории с флагом -r"""
    source_dir = test_directory / 'sourcedir'
    source_dir.mkdir()
    (source_dir / 'file.txt').write_text('content')
    
    result = cp_command.execute(['sourcedir', 'destdir'], ['-r'], shell_context)
    
    dest_dir = test_directory / 'destdir'
    assert dest_dir.exists()
    assert (dest_dir / 'file.txt').exists()
    assert 'скопирована' in result


def test_cp_directory_without_r_flag_fails(cp_command, shell_context, test_directory):
    """Тест что копирование директории без -r не работает"""
    source_dir = test_directory / 'sourcedir'
    source_dir.mkdir()
    
    with pytest.raises(InputValidationError):
        cp_command.execute(['sourcedir', 'destdir'], [], shell_context)


def test_cp_wrong_number_of_arguments(cp_command, shell_context):
    """Тест неправильного количества аргументов"""
    with pytest.raises(InputValidationError):
        cp_command.execute(['only_one'], [], shell_context)
    
    with pytest.raises(InputValidationError):
        cp_command.execute(['one', 'two', 'three'], [], shell_context)


def test_cp_nonexistent_source(cp_command, shell_context):
    """Тест копирования несуществующего файла"""
    with pytest.raises(InputValidationError):
        cp_command.execute(['nonexistent.txt', 'dest.txt'], [], shell_context)