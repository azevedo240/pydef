"""Rotas HTTP do motor."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware

from pydef_engine import __version__, sandbox
from pydef_engine.auth import bearer_auth
from pydef_engine.pdfinfo import InvalidPdf, pdf_info

MAX_BODY_BYTES = 500 * 1024 * 1024
UNPROCESSABLE = status.HTTP_422_UNPROCESSABLE_CONTENT


async def read_pdf_body(request: Request) -> bytes:
    declared = request.headers.get("content-length")
    if declared is not None and int(declared) > MAX_BODY_BYTES:
        raise HTTPException(status.HTTP_413_CONTENT_TOO_LARGE, detail="too_large")
    body = bytearray()
    async for chunk in request.stream():
        body.extend(chunk)
        if len(body) > MAX_BODY_BYTES:
            raise HTTPException(status.HTTP_413_CONTENT_TOO_LARGE, detail="too_large")
    if not body:
        raise HTTPException(UNPROCESSABLE, detail="empty_body")
    return bytes(body)


def create_app(token: str, allowed_origins: list[str]) -> FastAPI:
    @asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        yield
        sandbox.shutdown()

    app = FastAPI(
        title="PYDEF engine",
        version=__version__,
        dependencies=[Depends(bearer_auth(token))],
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_methods=["GET", "POST"],
        allow_headers=["Authorization", "Content-Type"],
    )

    @app.get("/health")
    async def health() -> dict[str, Any]:
        return {"ok": True, "version": __version__}

    @app.post("/pdf/info")
    async def info(body: bytes = Depends(read_pdf_body)) -> dict[str, Any]:
        try:
            return await sandbox.run_isolated(pdf_info, body)
        except InvalidPdf as exc:
            raise HTTPException(UNPROCESSABLE, detail="invalid_pdf") from exc
        except sandbox.SandboxError as exc:
            raise HTTPException(UNPROCESSABLE, detail=f"engine_{exc}") from exc

    return app
