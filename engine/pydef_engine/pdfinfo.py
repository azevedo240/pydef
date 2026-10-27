"""Informação básica sobre um PDF (corre num processo do sandbox)."""

from __future__ import annotations

import io
from typing import Any

import pikepdf


class InvalidPdf(Exception):
    pass


def _iter_fields(fields: Any) -> Any:
    for field in fields:
        yield field
        kids = field.get("/Kids")
        if kids is not None:
            yield from _iter_fields(kids)


def pdf_info(data: bytes) -> dict[str, Any]:
    try:
        pdf = pikepdf.open(io.BytesIO(data))
    except pikepdf.PasswordError:
        return {
            "pages": None,
            "encrypted": True,
            "needs_password": True,
            "has_form": None,
            "has_signatures": None,
        }
    except pikepdf.PdfError as exc:
        raise InvalidPdf(str(exc)) from exc

    with pdf:
        acroform = pdf.Root.get("/AcroForm")
        fields = list(_iter_fields(acroform.get("/Fields", []))) if acroform is not None else []
        has_signatures = any(
            f.get("/FT") == pikepdf.Name.Sig and f.get("/V") is not None for f in fields
        )
        return {
            "pages": len(pdf.pages),
            "encrypted": pdf.is_encrypted,
            "needs_password": False,
            "has_form": any(f.get("/FT") != pikepdf.Name.Sig for f in fields),
            "has_signatures": has_signatures,
        }
