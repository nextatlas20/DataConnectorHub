"""Interval based REST poller."""

import time


def poll(fetch, interval_seconds, max_polls=None):
    polls = 0
    while max_polls is None or polls < max_polls:
        yield fetch()
        polls += 1
        if max_polls is None or polls < max_polls:
            time.sleep(interval_seconds)
