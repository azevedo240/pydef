"""Arranque do motor: porta livre, token de sessão, handshake no stdout e watchdog no stdin.

Protocolo com o processo pai (o shell Tauri):
1. O motor escreve UMA linha JSON no stdout: {"port": int, "token": str, "version": str}.
2. Todos os pedidos HTTP têm de levar `Authorization: Bearer <token>`.
3. Quando o stdin do motor fecha (a app fechou ou morreu), o motor termina.
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
import socket
import sys
import threading

import uvicorn

from pydef_engine import __version__
from pydef_engine.api import create_app

HOST = "127.0.0.1"
# Origem da interface no Tauri 2 em Windows e servidor de desenvolvimento do Vite.
DEFAULT_ORIGINS = ["http://tauri.localhost", "https://tauri.localhost", "http://localhost:1420"]


def _watch_stdin() -> None:
    """Termina o processo assim que o stdin chega ao fim (o pai deixou de existir)."""
    try:
        while sys.stdin.buffer.read(1024):
            pass
    finally:
        os._exit(0)


def run(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="pydef_engine")
    parser.add_argument(
        "--no-stdin-watchdog",
        action="store_true",
        help="Não terminar quando o stdin fecha (útil ao correr à mão num terminal).",
    )
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    if args.worker:
        # Processo trabalhador do sandbox: não abre servidor nem escreve o handshake.
        from pydef_engine.sandbox import worker_main

        worker_main()
        return

    # PYDEF_DEV_TOKEN / PYDEF_DEV_PORT: só para desenvolver a interface no navegador sem o Tauri.
    token = os.environ.get("PYDEF_DEV_TOKEN") or secrets.token_urlsafe(32)
    extra_origin = os.environ.get("PYDEF_DEV_ORIGIN")
    origins = DEFAULT_ORIGINS + ([extra_origin] if extra_origin else [])

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((HOST, int(os.environ.get("PYDEF_DEV_PORT", "0"))))
    port = sock.getsockname()[1]
    # Escutar já: um pedido que chegue logo a seguir ao handshake fica em fila até o uvicorn
    # arrancar, em vez de ser recusado.
    sock.listen(128)

    app = create_app(token=token, allowed_origins=origins)

    sys.stdout.write(json.dumps({"port": port, "token": token, "version": __version__}) + "\n")
    sys.stdout.flush()

    if not args.no_stdin_watchdog:
        threading.Thread(target=_watch_stdin, name="stdin-watchdog", daemon=True).start()

    server = uvicorn.Server(uvicorn.Config(app, log_level="warning", access_log=False))
    server.run(sockets=[sock])
