"""Partitioned parquet writer."""

import os


def partition_path(root: str, table: str, day: str) -> str:
    return os.path.join(root, table, f"dt={day}", "part-000.parquet")


def write_batch(rows, root, table, day, writer=None):
    path = partition_path(root, table, day)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if writer is not None:
        writer(rows, path)
    return path
