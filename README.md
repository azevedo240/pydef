# PYDEF

Leitor e editor de PDF para o escritório: app de desktop para Windows, feita com **Tauri 2** (interface React + EmbedPDF) e um **motor Python local** (pikepdf). Funciona sem internet; os PDFs nunca saem do PC. Só usa bibliotecas de licença permissiva (sem AGPL/GPL), para poder ser vendido.

- Relatório do projeto: <https://claude.ai/artifact/542DPwAo7DXNEGNxtP24QN>
- Plano das fases 0 e 1: [docs/plans/2026-10-24-pydef-fases-0-1-plano.md](docs/plans/2026-10-24-pydef-fases-0-1-plano.md)
- Pesquisa técnica (20 bibliotecas avaliadas): [docs/research/report.md](docs/research/report.md)

## Estrutura

| Pasta | O quê |
|---|---|
| `app/` | Interface (Vite + React + TypeScript), visualizador EmbedPDF 2.15 |
| `src-tauri/` | Shell Tauri 2 (Rust): lança o motor, lê e grava PDFs de forma atómica |
| `engine/` | Motor Python (FastAPI em `127.0.0.1`, token de sessão, operações isoladas em processos filhos) |
| `scripts/` | Empacotar o motor, verificar licenças, gerar PDFs de exemplo |

## Requisitos (Windows)

- Node 22+, Rust (via `rustup`), Visual Studio Build Tools com a carga de trabalho C++
- Python com `uv` (`pip install uv`)

> Se o nome de utilizador do Windows tiver acentos, o `uv` falha a instalar o Python. Define antes:
> `UV_PYTHON_INSTALL_DIR=F:\PdfSoftware\.uv-python` (ou outra pasta sem acentos).

## Desenvolvimento

```bash
npm install
cd engine && python -m uv sync && cd ..
npm run tauri dev
```

O `tauri dev` arranca o Vite, compila o Rust e lança o motor a partir de `engine/.venv`.

### Só no navegador (sem Tauri)

Útil para trabalhar na interface. Corre o motor com porta e token fixos:

```bash
cd engine && PYDEF_DEV_TOKEN=dev-token-local PYDEF_DEV_PORT=47810 .venv/Scripts/python.exe -m pydef_engine --no-stdin-watchdog
```

e cria `app/.env.development.local` com:

```
VITE_PYDEF_ENGINE_URL=http://127.0.0.1:47810
VITE_PYDEF_ENGINE_TOKEN=dev-token-local
```

Depois `npm run dev` e abre <http://localhost:1420>. Para abrir um PDF de exemplo pela consola:
`await __pydefOpenUrl('/@fs/F:/PdfSoftware/samples/exemplo-12-paginas.pdf')`
(gera os exemplos com `engine/.venv/Scripts/python.exe scripts/make_sample_pdfs.py`).

## Testes

```bash
npm run engine:test     # motor (pytest)
npm test                # interface (vitest)
cd src-tauri && cargo test
npm run licenses        # gera THIRD_PARTY_NOTICES.txt; falha se houver AGPL/GPL
```

## Instalador

```bash
npm run build:engine     # Nuitka → src-tauri/resources/engine/
python scripts/smoke_engine.py   # testa o pydef_engine.exe empacotado
npm run build:installer  # NSIS em src-tauri/target/release/bundle/nsis/
```

## Protocolo entre a app e o motor

1. O Tauri lança o motor com o stdin em *pipe*.
2. O motor escreve uma linha JSON `{"port", "token", "version"}` no stdout.
3. A interface faz pedidos a `http://127.0.0.1:<port>` com `Authorization: Bearer <token>`; o CORS só aceita a origem do Tauri.
4. Quando a app fecha (ou rebenta), o stdin fecha e o motor termina sozinho.
