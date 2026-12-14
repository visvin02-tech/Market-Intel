"""In-memory per-client sliding-window rate limiter for free-tier proxy protection."""
from __future__ import annotations

import math
import threading
import time
from collections import deque
from collections.abc import Callable


class SlidingWindowRateLimiter:
    """Thread-safe best-effort limiter; state resets on process restart."""

    def __init__(self, clock: Callable[[], float] = time.monotonic):
        self._clock = clock
        self._events: dict[str, deque[float]] = {}
        self._lock = threading.Lock()

    def check(self, key: str, limit: int, window_seconds: int = 60) -> int | None:
        if limit < 1 or window_seconds < 1:
            raise ValueError("Rate limit and window must be positive")
        now = self._clock()
        with self._lock:
            events = self._events.setdefault(key, deque())
            while events and now - events[0] >= window_seconds:
                events.popleft()
            if len(events) >= limit:
                return max(1, math.ceil(window_seconds - (now - events[0])))
            events.append(now)
            if len(self._events) > 10000:
                stale = [name for name, values in self._events.items() if not values or now - values[-1] >= window_seconds]
                for name in stale:
                    self._events.pop(name, None)
            return None
