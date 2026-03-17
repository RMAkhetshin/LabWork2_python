from dataclasses import dataclass


@dataclass
class ShellContext:
    current_dir: str
    home_dir: str
    username: str
