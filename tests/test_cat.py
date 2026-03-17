import pytest

from core.errors import InputValidationError, ShellError


def test_cat_reads_file(cat_command, shell_context, test_directory):
    """Тест чтения файла командой cat"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('Hello, World!')
    
    result = cat_command.execute(['test.txt'], [], shell_context)
    assert result == 'Hello, World!'


def test_cat_reads_multiple_files(cat_command, shell_context, test_directory):
    """Тест чтения нескольких файлов"""
    file1 = test_directory / 'file1.txt'
    file2 = test_directory / 'file2.txt'
    file1.write_text('First file')
    file2.write_text('Second file')
    
    result = cat_command.execute(['file1.txt', 'file2.txt'], [], shell_context)
    assert result == 'First file\nSecond file'


def test_cat_no_arguments(cat_command, shell_context):
    """Тест что cat требует аргументы"""
    with pytest.raises(InputValidationError):
        cat_command.execute([], [], shell_context)


def test_cat_nonexistent_file(cat_command, shell_context):
    """Тест чтения несуществующего файла"""
    with pytest.raises(ShellError):
        cat_command.execute(['nonexistent.txt'], [], shell_context)


def test_cat_directory_fails(cat_command, shell_context, test_directory):
    """Тест что cat не может читать директории"""
    (test_directory / 'testdir').mkdir()
    
    with pytest.raises(ShellError):
        cat_command.execute(['testdir'], [], shell_context)