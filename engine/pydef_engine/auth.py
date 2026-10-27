"""Verificação do token de sessão em cada pedido."""

from __future__ import annotations

import secrets
from collections.abc import Awaitable, Callable

from fastapi import Header, HTTPException, status


def bearer_auth(token: str) -> Callable[..., Awaitable[None]]:
    expected = f"Bearer {token}".encode()

    async def check(authorization: str | None = Header(default=None)) -> None:
        if authorization is None or not secrets.compare_digest(authorization.encode(), expected):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized")

    return check
