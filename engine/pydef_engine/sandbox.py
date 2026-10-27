"""Corre operações sobre PDFs em processos trabalhadores.

Um PDF malicioso que faça rebentar a biblioteca nativa (qpdf, PDFium) ou que bloqueie mata só o
trabalhador; o servidor continua a responder e o trabalhador é substituído.

Os trabalhadores são o próprio motor em modo `--worker` (não usamos `multiprocessing`: no
executável empacotado pelo Nuitka, no Windows, o filho não consegue duplicar o canal do pai).
Protocolo no stdin/stdout do trabalhador: mensagens pickle com prefixo de tamanho (8 bytes).
  pedido:   ("modulo:funcao", args)
  resposta: ("ok", resultado) | ("err", excecao)
"""

from __future__ import annotations

import asyncio
import importlib
import os
import pickle  # noqa: S403 — só entre o motor e os seus próprios trabalhadores
import struct
import subprocess
import sys
import threading
from collections.abc import Callable
from typing import IO, Any

DEFAULT_TIMEOUT_S = 60.0
MAX_WORKERS = 2

_HEADER = struct.Struct("!Q")


class SandboxError(Exception):
    """A operação não terminou: o trabalhador morreu ou passou o tempo limite."""


def _send(stream: IO[bytes], obj: object) -> None:
    data = pickle.dumps(obj, protocol=pickle.HIGHEST_PROTOCOL)
    stream.write(_HEADER.pack(len(data)))
    stream.write(data)
    stream.flush()


def _read_exact(stream: IO[bytes], n: int) -> bytes:
    chunks = bytearray()
    while len(chunks) < n:
        chunk = stream.read(n - len(chunks))
        if not chunk:
            raise EOFError
        chunks.extend(chunk)
    return bytes(chunks)


def _recv(stream: IO[bytes]) -> Any:
    (size,) = _HEADER.unpack(_read_exact(stream, _HEADER.size))
    return pickle.loads(_read_exact(stream, size))  # noqa: S301


def _resolve(target: str) -> Callable[..., Any]:
    module_name, _, qualname = target.partition(":")
    obj: Any = importlib.import_module(module_name)
    for part in qualname.split("."):
        obj = getattr(obj, part)
    return obj  # type: ignore[no-any-return]


def worker_main() -> None:
    """Ciclo do trabalhador: executa pedidos até o stdin fechar."""
    stdin, stdout = sys.stdin.buffer, sys.stdout.buffer
    # Um print() de uma biblioteca não pode corromper o protocolo.
    sys.stdout = sys.stderr
    while True:
        try:
            target, args = _recv(stdin)
        except EOFError:
            return
        try:
            reply: tuple[str, object] = ("ok", _resolve(target)(*args))
        except Exception as exc:  # noqa: BLE001 — a exceção segue para o processo pai
            reply = ("err", exc)
        try:
            _send(stdout, reply)
        except (pickle.PicklingError, TypeError, AttributeError) as exc:
            _send(stdout, ("err", RuntimeError(f"resposta não serializável: {exc!r}")))


def _worker_command() -> list[str]:
    exe = os.path.basename(sys.executable).lower()
    if exe.startswith("python"):
        return [sys.executable, "-m", "pydef_engine", "--worker"]
    # Executável empacotado: o próprio pydef_engine.exe.
    return [sys.executable, "--worker"]


class _Worker:
    def __init__(self) -> None:
        env = dict(os.environ)
        # Em desenvolvimento o trabalhador vê os mesmos módulos que o pai (incluindo os testes).
        env["PYTHONPATH"] = os.pathsep.join(p for p in sys.path if p)
        flags = 0x0800_0000 if sys.platform == "win32" else 0  # CREATE_NO_WINDOW
        self.proc = subprocess.Popen(  # noqa: S603
            _worker_command(),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            env=env,
            creationflags=flags,
        )

    def call(self, target: str, args: tuple[Any, ...], timeout: float) -> tuple[str, Any]:
        box: dict[str, Any] = {}

        def exchange() -> None:
            assert self.proc.stdin is not None and self.proc.stdout is not None
            try:
                _send(self.proc.stdin, (target, args))
                box["reply"] = _recv(self.proc.stdout)
            except (EOFError, OSError) as exc:
                box["crash"] = exc

        thread = threading.Thread(target=exchange, daemon=True)
        thread.start()
        thread.join(timeout)
        if thread.is_alive():
            self.kill()
            raise SandboxError("timeout")
        if "crash" in box:
            self.kill()
            raise SandboxError("crashed")
        return box["reply"]  # type: ignore[no-any-return]

    def kill(self) -> None:
        if self.proc.poll() is None:
            self.proc.kill()
        self.proc.wait()


_lock = threading.Lock()
_idle: list[_Worker] = []
_slots = threading.BoundedSemaphore(MAX_WORKERS)


def _call_blocking(target: str, args: tuple[Any, ...], timeout: float) -> Any:
    with _slots:
        with _lock:
            worker = _idle.pop() if _idle else None
        if worker is None or worker.proc.poll() is not None:
            worker = _Worker()
        status, value = worker.call(target, args, timeout)  # SandboxError: trabalhador descartado
        with _lock:
            _idle.append(worker)
    if status == "err":
        raise value
    return value


async def run_isolated[T](
    fn: Callable[..., T], *args: Any, timeout: float = DEFAULT_TIMEOUT_S
) -> T:
    target = f"{fn.__module__}:{fn.__qualname__}"
    result: T = await asyncio.to_thread(_call_blocking, target, args, timeout)
    return result


def shutdown() -> None:
    with _lock:
        workers, _idle[:] = list(_idle), []
    for worker in workers:
        worker.kill()
