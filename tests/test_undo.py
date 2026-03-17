import pytest
from pathlib import Path

from core.errors import ShellError
from core.undo import UndoAction


def test_undo_with_empty_history(undo, shell_context):
    """Тест undo когда нет истории операций"""
    with pytest.raises(ShellError):
        undo.execute([], [], shell_context)


def test_undo_restores_moved_file(undo, shell_context, test_directory):
    """Тест отмены перемещения файла"""
    # Создаем файл в конечном местоположении (как будто mv уже выполнен)
    dest_file = test_directory / 'dest.txt'
    source_file = test_directory / 'source.txt'
    dest_file.write_text('test content')
    
    # Имитируем запись undo для mv: source.txt -> dest.txt
    # В undo записи src и dst означают: переместить из dst в src
    undo_record = UndoAction(
        operation_type='mv',
        source_path=str(source_file),  # куда вернуть
        target_path=str(dest_file),    # откуда взять
        replace_existing=False
    )
    undo._undo_repo.add([undo_record])
    
    # Выполняем undo
    result = undo.execute([], [], shell_context)
    
    # Файл должен вернуться на место
    assert source_file.exists()
    assert not dest_file.exists()
    assert source_file.read_text() == 'test content'
    assert 'Откат' in result


def test_undo_restores_removed_file(undo, shell_context, test_directory):
    """Тест отмены удаления файла"""
    # Создаем backup файл (имитируем что rm переместил файл в trash)
    backup_file = test_directory / '.trash' / 'test.txt.backup'
    backup_file.parent.mkdir(exist_ok=True)
    backup_file.write_text('test content')
    
    original_file = test_directory / 'test.txt'
    
    # Имитируем операцию rm
    undo_record = UndoAction(
        operation_type='rm',
        source_path=str(original_file),  # куда восстановить
        target_path=str(backup_file),    # откуда взять
        replace_existing=False
    )
    undo._undo_repo.add([undo_record])
    
    # Выполняем undo
    result = undo.execute([], [], shell_context)
    
    # Файл должен восстановиться
    assert original_file.exists()
    assert original_file.read_text() == 'test content'
    assert 'Восстановлен' in result


@pytest.fixture
def undo(undo_storage):
    from interface_adapters.command.undo import Undo
    return Undo(undo_storage)