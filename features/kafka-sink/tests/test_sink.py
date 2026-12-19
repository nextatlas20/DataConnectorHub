from impl.sink import publish


class _Producer:
    def __init__(self):
        self.sent = []

    def send(self, topic, value=None):
        self.sent.append((topic, value))


def test_publish_sends_every_row():
    producer = _Producer()
    publish(producer, "conn", [{"a": 1}, {"a": 2}])
    assert len(producer.sent) == 2
