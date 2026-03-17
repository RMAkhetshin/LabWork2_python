import getpass
import logging
import os
from pathlib import Path

from infrastructure.cli import CLIAdapter
from core.command import Command
from core.context import ShellContext
from interface_adapters.command.cat import CatCommand
from interface_adapters.command.cd import CdCommand
from interface_adapters.command.cp import Cp
from interface_adapters.command.exit import ExitCommand
from interface_adapters.command.grep import Grep
from interface_adapters.command.history import History as HistoryCommand
from interface_adapters.command.ls import Ls
from interface_adapters.command.mkdir import Mkdir
from interface_adapters.command.mv import Mv
from interface_adapters.command.pwd import PwdCommand
from interface_adapters.command.rm import Rm
from interface_adapters.command.tar import Tar
from interface_adapters.command.undo import Undo
from interface_adapters.command.untar import Untar
from interface_adapters.command.unzip import Unzip
from interface_adapters.command.whoami import WhoAmICommand
from interface_adapters.command.zip import Zip
from interface_adapters.history_repository import History as HistoryRepositoryImpl
from interface_adapters.undo_repository import UndoRepository
from application.shell import Shell

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))


logging.basicConfig(
    filename='shell.log',
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding='utf-8',
)


def main() -> None:
    undo_repo = UndoRepository()
    history_repo = HistoryRepositoryImpl()
    trash_dir = os.path.join(ROOT_DIR, '.trash')
    list_cmds = [
        ExitCommand(),
        PwdCommand(),
        WhoAmICommand(),
        Ls(),
        CdCommand(),
        Mv(),
        Cp(),
        Mkdir(),
        Zip(),
        Unzip(),
        Tar(),
        Untar(),
        Rm(trash_dir),
        CatCommand(),
        Grep(),
        Undo(undo_repo),
        HistoryCommand(history_repo),
    ]
    commands = {cmd.name: cmd for cmd in list_cmds}
    context = ShellContext(
        current_dir=os.getcwd(),
        username=getpass.getuser(),
        home_dir=str(Path.home()),
    )
    shell = Shell(
        history=history_repo, undo_repo=undo_repo, context=context, commands=commands
    )
    cli = CLIAdapter(shell)
    cli.run()


if __name__ == '__main__':
    main()
