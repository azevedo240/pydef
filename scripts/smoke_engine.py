"""Teste rápido do motor empacotado (pydef_engine.exe).

Uso: python scripts/smoke_engine.py [caminho/para/pydef_engine.exe]
"""

from __future__ import annotations

import io
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_EXE = ROOT / "src-tauri" / "resources" / "engine" / "pydef_engine.exe"

# PDF mínimo de 1 página (sem dependências para gerar).
MINIMAL_PDF = (
    b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n"
    b"2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
    b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]>>endobj\n"
    b"trailer<</Root 1 0 R>>\n%%EOF\n"
)


def request(port: int, token: str, path: str, body: bytes | None = None) -> dict[str, object]:
    req = urllib.request.Request(  # noqa: S310
        f"http://127.0.0.1:{port}{path}",
        data=body,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/pdf"},
        method="POST" if body is not None else "GET",
    )
    with urllib.request.urlopen(req, timeout=30) as response:  # noqa: S310
        return json.load(io.TextIOWrapper(response, encoding="utf-8"))


def main() -> int:
    exe = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_EXE
    started = time.monotonic()
    proc = subprocess.Popen([str(exe)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)  # noqa: S603
    try:
        assert proc.stdout is not None and proc.stdin is not None
        handshake = json.loads(proc.stdout.readline())
        print(f"handshake em {time.monotonic() - started:.1f}s: versão {handshake['version']}")
        port, token = handshake["port"], handshake["token"]

        print("health:", request(port, token, "/health"))
        info = request(port, token, "/pdf/info", MINIMAL_PDF)
        print("pdf/info:", info)
        assert info["pages"] == 1

        proc.stdin.close()
        code = proc.wait(timeout=10)
        print(f"motor terminou ao fechar o stdin (código {code})")
        return 0 if code == 0 else 1
    finally:
        if proc.poll() is None:
            proc.kill()


if __name__ == "__main__":
    raise SystemExit(main())
