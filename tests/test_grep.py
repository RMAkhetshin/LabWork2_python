import pytest

from core.errors import InputValidationError


def test_grep_finds_pattern(grep_command, shell_context, test_directory):
    """Тест поиска подстроки в файле"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('Hello World\nThis is a test\nHello again')
    
    result = grep_command.execute(['Hello', 'test.txt'], [], shell_context)
    
    assert 'test.txt:1:Hello World' in result
    assert 'test.txt:3:Hello again' in result
    assert 'This is a test' not in result


def test_grep_case_insensitive(grep_command, shell_context, test_directory):
    """Тест поиска без учета регистра"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('Hello World\nhello world')
    
    result = grep_command.execute(['HELLO', 'test.txt'], ['-i'], shell_context)
    
    assert 'test.txt:1:Hello World' in result
    assert 'test.txt:2:hello world' in result


def test_grep_no_matches(grep_command, shell_context, test_directory):
    """Тест когда совпадений не найдено"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('Hello World\nThis is a test')
    
    result = grep_command.execute(['xyz', 'test.txt'], [], shell_context)
    
    assert result == 'Совпадений не найдено'


def test_grep_wrong_number_of_arguments(grep_command, shell_context):
    """Тест неправильного количества аргументов"""
    with pytest.raises(InputValidationError):
        grep_command.execute(['only_pattern'], [], shell_context)
    
    with pytest.raises(InputValidationError):
        grep_command.execute(['pattern', 'file1', 'file2'], [], shell_context)


def test_grep_nonexistent_file(grep_command, shell_context):
    """Тест поиска в несуществующем файле"""
    with pytest.raises(InputValidationError):
        grep_command.execute(['pattern', 'nonexistent.txt'], [], shell_context)