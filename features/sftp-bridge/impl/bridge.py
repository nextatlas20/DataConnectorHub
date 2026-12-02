"""SFTP transfer bridge."""


def remote_path(drop_dir: str, filename: str) -> str:
    return f"{drop_dir.rstrip('/')}/{filename}"
