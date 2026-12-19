"""Shared worker scheduling helpers for connector jobs."""

from __future__ import annotations

import datetime as _dt
from typing import Iterator


def minute_slots(start: _dt.datetime, count: int) -> Iterator[_dt.datetime]:
    """Yield `count` one-minute slots starting at `start`."""
    cursor = start
    for _ in range(count):
        yield cursor
        cursor += _dt.timedelta(minutes=1)


def is_business_hour(ts: _dt.datetime, tz_offset: int = 0) -> bool:
    """True when the wall-clock hour falls inside 08:00-19:00 local time."""
    local = ts + _dt.timedelta(hours=tz_offset)
    return 8 <= local.hour < 19
