"""Gera THIRD_PARTY_NOTICES.txt e falha se encontrar dependências AGPL/GPL.

Python: dependências de produção do motor (pip-licenses no ambiente do motor).
npm: dependências de produção da interface (package-lock.json + package.json de cada pacote).

Uso (na raiz do projeto):
    python -m uv run --project engine --with pip-licenses python scripts/check_licenses.py
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# GPL e AGPL proíbem fechar o código; LGPL é aceite (ligação dinâmica / processo à parte).
FORBIDDEN = re.compile(r"(?<!L)(A?GPL|GNU General Public|Affero)", re.IGNORECASE)
# Ferramentas de desenvolvimento: não são distribuídas no instalador.
PY_DEV_ONLY = {
    "pytest",
    "pip-licenses",
    "ruff",
    "mypy",
    "httpx2",
    "nuitka",
    "pluggy",
    "iniconfig",
    "pygments",
    "prettytable",
    "wcwidth",
    "mypy-extensions",
    "pathspec",
    "packaging",
    "colorama",
    "tomli",
}


def python_licenses() -> list[tuple[str, str, str]]:
    out = subprocess.run(  # noqa: S603
        [sys.executable, "-m", "piplicenses", "--format=json", "--with-system"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return [
        (p["Name"], p["Version"], p["License"])
        for p in json.loads(out)
        if p["Name"].lower() not in PY_DEV_ONLY and p["Name"] != "pydef-engine"
    ]


def npm_licenses() -> list[tuple[str, str, str]]:
    lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
    result = []
    for path, meta in lock.get("packages", {}).items():
        if not path or meta.get("dev") or meta.get("devOptional"):
            continue
        pkg_json = ROOT / path / "package.json"
        license_ = meta.get("license")
        if license_ is None and pkg_json.exists():
            license_ = json.loads(pkg_json.read_text(encoding="utf-8")).get("license")
        result.append((path.removeprefix("node_modules/"), meta.get("version", "?"), str(license_)))
    return result


def main() -> int:
    rows = [("python", *r) for r in python_licenses()] + [("npm", *r) for r in npm_licenses()]
    bad = [r for r in rows if FORBIDDEN.search(r[3])]
    unknown = [r for r in rows if r[3] in ("None", "UNKNOWN", "")]

    lines = ["PYDEF — avisos de terceiros", ""]
    lines += [f"[{eco}] {name} {version} — {lic}" for eco, name, version, lic in sorted(rows)]
    (ROOT / "THIRD_PARTY_NOTICES.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(rows)} dependências listadas em THIRD_PARTY_NOTICES.txt")

    for eco, name, version, _lic in unknown:
        print(f"AVISO: licença desconhecida: [{eco}] {name} {version}")
    for eco, name, version, lic in bad:
        print(f"ERRO: licença proibida: [{eco}] {name} {version} — {lic}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
