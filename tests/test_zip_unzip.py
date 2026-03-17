import pytest
import zipfile

from core.errors import InputValidationError


def test_zip_creates_archive(zip_cmd, shell_context, test_directory):
    """Тест создания zip архива"""
    # Создаем тестовый файл
    test_file = test_directory / 'test.txt'
    test_file.write_text('test content')
    
    result = zip_cmd.execute(['test.txt', 'archive.zip'], [], shell_context)
    
    # Проверяем что архив создан
    archive_path = test_directory / 'archive.zip'
    assert archive_path.exists()
    assert 'заархивирован' in result
    
    # Проверяем содержимое архива
    with zipfile.ZipFile(archive_path, 'r') as zf:
        assert 'test.txt' in zf.namelist()


def test_zip_directory_with_r_flag(zip_cmd, shell_context, test_directory):
    """Тест архивации директории с флагом -r"""
    # Создаем тестовую директорию
    test_dir = test_directory / 'testdir'
    test_dir.mkdir()
    (test_dir / 'file.txt').write_text('content')
    
    result = zip_cmd.execute(['testdir', 'archive.zip'], ['-r'], shell_context)
    
    archive_path = test_directory / 'archive.zip'
    assert archive_path.exists()
    assert 'заархивирована' in result


def test_zip_directory_without_r_flag_fails(zip_cmd, shell_context, test_directory):
    """Тест что архивация директории без -r не работает"""
    test_dir = test_directory / 'testdir'
    test_dir.mkdir()
    
    with pytest.raises(InputValidationError):
        zip_cmd.execute(['testdir', 'archive.zip'], [], shell_context)


def test_zip_wrong_extension(zip_cmd, shell_context, test_directory):
    """Тест неправильного расширения архива"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('content')
    
    with pytest.raises(InputValidationError):
        zip_cmd.execute(['test.txt', 'archive.tar'], [], shell_context)


def test_unzip_extracts_archive(unzip_cmd, shell_context, test_directory):
    """Тест распаковки zip архива"""
    # Создаем тестовый архив
    archive_path = test_directory / 'test.zip'
    with zipfile.ZipFile(archive_path, 'w') as zf:
        zf.writestr('test.txt', 'test content')
    
    result = unzip_cmd.execute(['test.zip'], [], shell_context)
    
    # Проверяем что файл распакован
    extracted_file = test_directory / 'test.txt'
    assert extracted_file.exists()
    assert extracted_file.read_text() == 'test content'
    assert 'распакован' in result


@pytest.fixture
def zip_cmd():
    from interface_adapters.command.zip import Zip
    return Zip()


@pytest.fixture
def unzip_cmd():
    from interface_adapters.command.unzip import Unzip
    return Unzip()