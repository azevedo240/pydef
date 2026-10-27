"""Gera PDFs de exemplo em samples/ para testes manuais do visualizador.

Uso: engine/.venv/Scripts/python.exe scripts/make_sample_pdfs.py
"""

from __future__ import annotations

from pathlib import Path

import pikepdf

OUT = Path(__file__).resolve().parent.parent / "samples"


def text_page(pdf: pikepdf.Pdf, lines: list[str]) -> None:
    font = pdf.make_indirect(
        pikepdf.Dictionary(
            Type=pikepdf.Name.Font,
            Subtype=pikepdf.Name.Type1,
            BaseFont=pikepdf.Name.Helvetica,
            Encoding=pikepdf.Name.WinAnsiEncoding,
        )
    )
    ops = ["BT", "/F1 20 Tf", "72 760 Td", "26 TL"]
    for line in lines:
        escaped = line.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        ops.append(f"({escaped}) '")
    ops.append("ET")
    content = "\n".join(ops).encode("cp1252")
    page = pikepdf.Dictionary(
        Type=pikepdf.Name.Page,
        MediaBox=pikepdf.Array([0, 0, 595, 842]),
        Resources=pikepdf.Dictionary(Font=pikepdf.Dictionary(F1=font)),
        Contents=pdf.make_stream(content),
    )
    pdf.pages.append(pikepdf.Page(page))


def main() -> None:
    OUT.mkdir(exist_ok=True)

    pdf = pikepdf.new()
    for n in range(1, 13):
        text_page(
            pdf,
            [
                f"PYDEF - documento de teste, pagina {n}",
                "Contrato de prestação de serviços",
                "Cláusula 1.ª: O cliente aceita as condições.",
                "Pesquisar por: orçamento" if n % 4 == 0 else "Texto corrido da página.",
            ],
        )
    pdf.save(OUT / "exemplo-12-paginas.pdf")

    pdf = pikepdf.new()
    text_page(pdf, ["Documento confidencial", "Palavra-passe: segredo"])
    encryption = pikepdf.Encryption(owner="dono", user="segredo")
    pdf.save(OUT / "protegido-segredo.pdf", encryption=encryption)

    print(f"PDFs criados em {OUT}")


if __name__ == "__main__":
    main()
