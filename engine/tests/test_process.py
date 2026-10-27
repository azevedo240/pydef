"""Testes do processo real: handshake no stdout e fim quando o stdin fecha."""

from __future__ import annotations

import json
import socket
import subprocess
import sys
import urllib.request

import pytest


@pytest.fixture
def engine() -> subprocess.Popen[bytes]:
    proc = subprocess.Popen(
        [sys.executable, "-m", "pydef_engine"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
    )
    yield proc
    if proc.poll() is None:
        proc.kill()


def test_handshake_and_health(engine: subprocess.Popen[bytes]) -> None:
    assert engine.stdout is not None
    handshake = json.loads(engine.stdout.readline())
    assert set(handshake) == {"port", "token", "version"}
    assert len(handshake["token"]) >= 40

    request = urllib.request.Request(
        f"http://127.0.0.1:{handshake['port']}/health",
        headers={"Authorization": f"Bearer {handshake['token']}"},
    )
    with urllib.request.urlopen(request, timeout=10) as response:  # noqa: S310
        assert json.loads(response.read())["ok"] is True


def test_accepts_connection_immediately_after_handshake(engine: subprocess.Popen[bytes]) -> None:
    assert engine.stdout is not None
    handshake = json.loads(engine.stdout.readline())
    # Sem esperas: o socket já tem de estar a escutar quando o handshake é escrito.
    with socket.create_connection(("127.0.0.1", handshake["port"]), timeout=5):
        pass


def test_exits_when_stdin_closes(engine: subprocess.Popen[bytes]) -> None:
    assert engine.stdout is not None and engine.stdin is not None
    engine.stdout.readline()
    engine.stdin.close()
    assert engine.wait(timeout=5) == 0
