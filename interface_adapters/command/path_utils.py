from pathlib import Path

from core.context import ShellContext


def resolve_user_path(input_path: str, shell_ctx: ShellContext) -> str:
    if input_path == '~' or input_path.startswith('~/'):
        return shell_ctx.home_dir + input_path[1:]
    user_prefix = f'~{shell_ctx.username}'
    if input_path == user_prefix or input_path.startswith(user_prefix + '/'):
        return shell_ctx.home_dir + input_path[len(user_prefix) :]
    return input_path


def resolve_absolute_path(input_path: str, shell_ctx: ShellContext) -> Path:
    resolved_input = resolve_user_path(input_path, shell_ctx)
    path_obj = Path(resolved_input)
    if not path_obj.is_absolute():
        path_obj = Path(shell_ctx.current_dir) / path_obj
    return path_obj.resolve(strict=False)
