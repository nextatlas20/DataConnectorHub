from impl.writer import partition_path


def test_partition_path_layout():
    assert partition_path("/lake", "orders", "2026-07-01").endswith(
        "orders/dt=2026-07-01/part-000.parquet"
    )
