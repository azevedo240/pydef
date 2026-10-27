from __future__ import annotations

import io

import pikepdf
import pytest
from fastapi.testclient import TestClient

from pydef_engine.api import create_app

TOKEN = "test-token"


def _save(pdf: pikepdf.Pdf, **kwargs: object) -> bytes:
    buf = io.BytesIO()
    pdf.save(buf, **kwargs)  # type: ignore[arg-type]
    return buf.getvalue()


def make_pdf(pages: int = 3) -> pikepdf.Pdf:
    pdf = pikepdf.new()
    for _ in range(pages):
        pdf.add_blank_page(page_size=(595, 842))
    return pdf


def _add_field(pdf: pikepdf.Pdf, field: pikepdf.Dictionary) -> None:
    field = pdf.make_indirect(field)
    page = pdf.pages[0]
    field.P = page.obj
    page.obj.Annots = pdf.make_indirect(pikepdf.Array([field]))
    pdf.Root.AcroForm = pdf.make_indirect(pikepdf.Dictionary(Fields=pikepdf.Array([field])))


@pytest.fixture
def plain_pdf() -> bytes:
    return _save(make_pdf(3))


@pytest.fixture
def encrypted_pdf() -> bytes:
    return _save(make_pdf(1), encryption=pikepdf.Encryption(owner="dono", user="segredo"))


@pytest.fixture
def form_pdf() -> bytes:
    pdf = make_pdf(1)
    _add_field(
        pdf,
        pikepdf.Dictionary(
            Type=pikepdf.Name.Annot,
            Subtype=pikepdf.Name.Widget,
            FT=pikepdf.Name.Tx,
            T=pikepdf.String("nome"),
            Rect=pikepdf.Array([50, 700, 300, 720]),
        ),
    )
    return _save(pdf)


@pytest.fixture
def signed_pdf() -> bytes:
    pdf = make_pdf(1)
    sig_value = pdf.make_indirect(
        pikepdf.Dictionary(Type=pikepdf.Name.Sig, Filter=pikepdf.Name("/Adobe.PPKLite"))
    )
    _add_field(
        pdf,
        pikepdf.Dictionary(
            Type=pikepdf.Name.Annot,
            Subtype=pikepdf.Name.Widget,
            FT=pikepdf.Name.Sig,
            T=pikepdf.String("assinatura"),
            Rect=pikepdf.Array([0, 0, 0, 0]),
            V=sig_value,
        ),
    )
    return _save(pdf)


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app(token=TOKEN, allowed_origins=["http://tauri.localhost"]))


@pytest.fixture
def auth() -> dict[str, str]:
    return {"Authorization": f"Bearer {TOKEN}"}
