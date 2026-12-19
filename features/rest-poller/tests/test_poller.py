from impl.poller import poll


def test_poll_honours_max_polls():
    assert list(poll(lambda: {"ok": True}, 0, max_polls=3)) == [{"ok": True}] * 3
