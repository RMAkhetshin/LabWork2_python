import os
import tempfile
from pathlib import Path

import pytest

from core.context import ShellContext
from interface_adapters.command.cat import CatCommand
from interface_adapters.command.cd import CdCommand
from interface_adapters.command.cp import Cp
from interface_adapters.command.grep import Grep
from interface_adapters.command.ls import Ls
from interface_adapters.command.mkdir import Mkdir
from interface_adapters.command.mv import Mv
from interface_adapters.command.pwd import PwdCommand
from interface_adapters.command.rm import Rm
from interface_adapters.command.whoami import WhoAmICommand
from interface_adapters.undo_repository import UndoRepository as UndoRepositoryImpl
from application.interface import UndoRepository


@pytest.fixture
def test_directory():
    """Создает временную директорию для тестов"""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield Path(temp_dir)


@pytest.fixture
def shell_context(test_directory):
    """Создает контекст команды с временной директорией"""
    return ShellContext(
        current_dir=str(test_directory),
        home_dir=str(test_directory),
        username='testuser'
    )


@pytest.fixture
def cat_command():
    return CatCommand()


@pytest.fixture
def ls_command():
    return Ls()


@pytest.fixture
def mkdir_command():
    return Mkdir()


@pytest.fixture
def cd_command():
    return CdCommand()


@pytest.fixture
def pwd_command():
    return PwdCommand()


@pytest.fixture
def whoami_command():
    return WhoAmICommand()


@pytest.fixture
def cp_command():
    return Cp()


@pytest.fixture
def mv_command():
    return Mv()


@pytest.fixture
def rm_command(test_directory):
    trash_dir = test_directory / '.trash'
    return Rm(str(trash_dir))


@pytest.fixture
def grep_command():
    return Grep()


@pytest.fixture
def undo_storage():
    return UndoRepositoryImpl()