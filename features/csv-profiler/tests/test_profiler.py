from pathlib import Path


def test_placeholder():
    assert Path("impl").name == "impl"
