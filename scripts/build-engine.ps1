# Empacota o motor Python com Nuitka (modo pasta) para src-tauri/resources/engine/.
# Uso: powershell -ExecutionPolicy Bypass -File scripts/build-engine.ps1
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$engine = Join-Path $root 'engine'
$out = Join-Path $engine 'build'
$target = Join-Path $root 'src-tauri\resources\engine'

# O uv falha a instalar o Python em caminhos com acentos (ex.: C:\Users\Flávio).
if (-not $env:UV_PYTHON_INSTALL_DIR) { $env:UV_PYTHON_INSTALL_DIR = Join-Path $root '.uv-python' }

# Na CI o uv é um comando; localmente pode estar só instalado como pacote Python.
function Invoke-Uv { if (Get-Command uv -ErrorAction SilentlyContinue) { uv @args } else { python -m uv @args } }

# Ambiente próprio para o build, só com dependências de produção (o .venv de desenvolvimento
# fica intacto, com pytest e mypy).
$env:UV_PROJECT_ENVIRONMENT = Join-Path $out '.venv-release'

Push-Location $engine
try {
    Invoke-Uv sync --frozen --no-dev
    # O uvicorn carrega estes submódulos por nome (string), por isso o Nuitka não os segue sozinho.
    Invoke-Uv run --frozen --no-dev --with nuitka python -m nuitka `
        --standalone `
        --assume-yes-for-downloads `
        --remove-output `
        --output-dir="$out" `
        --output-filename=pydef_engine.exe `
        --include-package=pydef_engine `
        --include-package=uvicorn.loops `
        --include-package=uvicorn.protocols `
        --include-package=uvicorn.lifespan `
        --nofollow-import-to=pydantic.mypy `
        --nofollow-import-to=mypy `
        --nofollow-import-to=pytest `
        --nofollow-import-to=PIL.ImageQt `
        --nofollow-import-to=PIL.ImageTk `
        pydef_engine/__main__.py
} finally {
    Pop-Location
}

if (Test-Path $target) { Remove-Item -Recurse -Force $target }
New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
Copy-Item -Recurse (Join-Path $out '__main__.dist') $target
Write-Output "Motor empacotado em $target"
