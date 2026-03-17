import pytest
import tarfile

from core.errors import InputValidationError


def test_tar_creates_archive(tar_cmd, shell_context, test_directory):
    """Тест создания tar.gz архива"""
    # Создаем тестовый файл
    test_file = test_directory / 'test.txt'
    test_file.write_text('test content')
    
    result = tar_cmd.execute(['test.txt', 'archive.tar.gz'], [], shell_context)
    
    # Проверяем что архив создан
    archive_path = test_directory / 'archive.tar.gz'
    assert archive_path.exists()
    assert 'заархивирован' in result


def test_tar_directory_with_r_flag(tar_cmd, shell_context, test_directory):
    """Тест архивации директории с флагом -r"""
    # Создаем тестовую директорию
    test_dir = test_directory / 'testdir'
    test_dir.mkdir()
    (test_dir / 'file.txt').write_text('content')
    
    result = tar_cmd.execute(['testdir', 'archive.tar.gz'], ['-r'], shell_context)
    
    archive_path = test_directory / 'archive.tar.gz'
    assert archive_path.exists()
    assert 'заархивирована' in result


def test_tar_wrong_extension(tar_cmd, shell_context, test_directory):
    """Тест неправильного расширения архива"""
    test_file = test_directory / 'test.txt'
    test_file.write_text('content')
    
    with pytest.raises(InputValidationError):
        tar_cmd.execute(['test.txt', 'archive.zip'], [], shell_context)


def test_untar_extracts_archive(untar_cmd, shell_context, test_directory):
    """Тест распаковки tar.gz архива"""
    # Создаем тестовый архив
    archive_path = test_directory / 'test.tar.gz'
    with tarfile.open(archive_path, 'w:gz') as tf:
        # Создаем временный файл для добавления в архив
        test_file = test_directory / 'temp_test.txt'
        test_file.write_text('test content')
        tf.add(str(test_file), arcname='test.txt')
        test_file.unlink()  # удаляем временный файл
    
    result = untar_cmd.execute(['test.tar.gz'], [], shell_context)
    
    # Проверяем что файл распакован
    extracted_file = test_directory / 'test.txt'
    assert extracted_file.exists()
    assert 'распакован' in result


@pytest.fixture
def tar_cmd():
    from interface_adapters.command.tar import Tar
    return Tar()


@pytest.fixture
def untar_cmd():
    from interface_adapters.command.untar import Untar
    return Untar()