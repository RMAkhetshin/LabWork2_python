import pytest

from core.errors import InputValidationError


def test_mv_moves_file(mv_command, shell_context, test_directory):
    """Тест перемещения файла"""
    source = test_directory / 'source.txt'
    source.write_text('test content')
    
    result = mv_command.execute(['source.txt', 'dest.txt'], [], shell_context)
    
    dest = test_directory / 'dest.txt'
    assert dest.exists()
    assert not source.exists()
    assert dest.read_text() == 'test content'
    assert 'dest.txt' in result


def test_mv_moves_file_to_directory(mv_command, shell_context, test_directory):
    """Тест перемещения файла в директорию"""
    source = test_directory / 'source.txt'
    source.write_text('test content')
    dest_dir = test_directory / 'destdir'
    dest_dir.mkdir()
    
    result = mv_command.execute(['source.txt', 'destdir'], [], shell_context)
    
    dest_file = dest_dir / 'source.txt'
    assert dest_file.exists()
    assert not source.exists()
    assert dest_file.read_text() == 'test content'


def test_mv_renames_directory(mv_command, shell_context, test_directory):
    """Тест переименования директории"""
    source_dir = test_directory / 'sourcedir'
    source_dir.mkdir()
    (source_dir / 'file.txt').write_text('content')
    
    result = mv_command.execute(['sourcedir', 'destdir'], [], shell_context)
    
    dest_dir = test_directory / 'destdir'
    assert dest_dir.exists()
    assert not source_dir.exists()
    assert (dest_dir / 'file.txt').exists()


def test_mv_wrong_number_of_arguments(mv_command, shell_context):
    """Тест неправильного количества аргументов"""
    with pytest.raises(InputValidationError):
        mv_command.execute(['only_one'], [], shell_context)
    
    with pytest.raises(InputValidationError):
        mv_command.execute(['one', 'two', 'three'], [], shell_context)


def test_mv_nonexistent_source(mv_command, shell_context):
    """Тест перемещения несуществующего файла"""
    with pytest.raises(InputValidationError):
        mv_command.execute(['nonexistent.txt', 'dest.txt'], [], shell_context)


def test_mv_existing_destination_fails(mv_command, shell_context, test_directory):
    """Тест что перемещение в существующий файл не работает"""
    source = test_directory / 'source.txt'
    dest = test_directory / 'dest.txt'
    source.write_text('source')
    dest.write_text('dest')
    
    with pytest.raises(InputValidationError):
        mv_command.execute(['source.txt', 'dest.txt'], [], shell_context)