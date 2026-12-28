from __future__ import annotations

import random
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .http import RetryPolicy

RETRY_STATUSES = frozenset({408, 429, 502, 503, 504})


def backoff(retry: RetryPolicy, attempt: int) -> float:
    """How long to wait after failed attempt number `attempt`, counted from 0."""
    return random.uniform(0, min(retry.max_delay, retry.base_delay * 2**attempt))  # noqa: S311
