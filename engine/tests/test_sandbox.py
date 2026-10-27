from __future__ import annotations

import asyncio
import os
import time

import pytest

from pydef_engine import sandbox


def _double(x: int) -> int:
    return x * 2


def _crash() -> None:
    os._exit(3)


def _hang() -> None:
    time.sleep(30)


def test_runs_in_child() -> None:
    assert asyncio.run(sandbox.run_isolated(_double, 21)) == 42


def test_crash_is_reported_and_pool_recovers() -> None:
    with pytest.raises(sandbox.SandboxError, match="crashed"):
        asyncio.run(sandbox.run_isolated(_crash))
    assert asyncio.run(sandbox.run_isolated(_double, 2)) == 4


def test_timeout_kills_worker_and_pool_recovers() -> None:
    with pytest.raises(sandbox.SandboxError, match="timeout"):
        asyncio.run(sandbox.run_isolated(_hang, timeout=1))
    assert asyncio.run(sandbox.run_isolated(_double, 5)) == 10
