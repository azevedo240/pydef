from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from pydef_engine import __version__, api


def test_health_requires_token(client: TestClient) -> None:
    assert client.get("/health").status_code == 401


def test_health_rejects_wrong_token(client: TestClient) -> None:
    response = client.get("/health", headers={"Authorization": "Bearer errado"})
    assert response.status_code == 401


def test_health_ok(client: TestClient, auth: dict[str, str]) -> None:
    response = client.get("/health", headers=auth)
    assert response.status_code == 200
    assert response.json() == {"ok": True, "version": __version__}


def test_cors_allows_tauri_origin_only(client: TestClient) -> None:
    preflight = {
        "Access-Control-Request-Method": "POST",
        "Access-Control-Request-Headers": "authorization",
    }
    ok = client.options("/health", headers={"Origin": "http://tauri.localhost", **preflight})
    assert ok.headers.get("access-control-allow-origin") == "http://tauri.localhost"
    bad = client.options("/health", headers={"Origin": "http://malicioso.example", **preflight})
    assert "access-control-allow-origin" not in bad.headers


def test_info_plain(client: TestClient, auth: dict[str, str], plain_pdf: bytes) -> None:
    response = client.post("/pdf/info", content=plain_pdf, headers=auth)
    assert response.status_code == 200
    assert response.json() == {
        "pages": 3,
        "encrypted": False,
        "needs_password": False,
        "has_form": False,
        "has_signatures": False,
    }


def test_info_encrypted(client: TestClient, auth: dict[str, str], encrypted_pdf: bytes) -> None:
    body = client.post("/pdf/info", content=encrypted_pdf, headers=auth).json()
    assert body["encrypted"] is True
    assert body["needs_password"] is True


def test_info_form(client: TestClient, auth: dict[str, str], form_pdf: bytes) -> None:
    body = client.post("/pdf/info", content=form_pdf, headers=auth).json()
    assert body["has_form"] is True
    assert body["has_signatures"] is False


def test_info_signed(client: TestClient, auth: dict[str, str], signed_pdf: bytes) -> None:
    body = client.post("/pdf/info", content=signed_pdf, headers=auth).json()
    assert body["has_signatures"] is True


def test_info_corrupt_keeps_engine_alive(client: TestClient, auth: dict[str, str]) -> None:
    response = client.post("/pdf/info", content=b"%PDF-1.7\nlixo sem estrutura", headers=auth)
    assert response.status_code == 422
    assert response.json()["detail"] == "invalid_pdf"
    assert client.get("/health", headers=auth).status_code == 200


def test_info_empty_body(client: TestClient, auth: dict[str, str]) -> None:
    response = client.post("/pdf/info", content=b"", headers=auth)
    assert response.status_code == 422


def test_info_rejects_too_large(
    client: TestClient, auth: dict[str, str], plain_pdf: bytes, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(api, "MAX_BODY_BYTES", 100)
    response = client.post("/pdf/info", content=plain_pdf, headers=auth)
    assert response.status_code == 413
    assert response.json()["detail"] == "too_large"
