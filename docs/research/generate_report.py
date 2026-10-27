#!/usr/bin/env python3
"""Gera report.md a partir de results/*.json e fields.yaml (PYDEF)."""
import json
import re
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parent
OUTLINE = yaml.safe_load((BASE / "outline.yaml").read_text(encoding="utf-8"))
FIELDS = yaml.safe_load((BASE / "fields.yaml").read_text(encoding="utf-8"))["fields"]
RESULTS = BASE / OUTLINE.get("execution", {}).get("output_dir", "./results")

CATEGORY_MAPPING = {
    "Basic Info": ["basic_info", "Basic Info", "Informação básica"],
    "Technical Features": ["technical_features", "technical_characteristics", "Technical Features", "Funcionalidades"],
    "Performance Metrics": ["performance_metrics", "performance", "Performance Metrics"],
    "Milestone Significance": ["milestone_significance", "milestones", "Milestone Significance"],
    "Business Info": ["business_info", "commercial_info", "Business Info", "Licença e comercial"],
    "Competition & Ecosystem": ["competition_ecosystem", "competition", "Competition & Ecosystem"],
    "History": ["history", "History"],
    "Market Positioning": ["market_positioning", "market", "Market Positioning", "Riscos e recomendação"],
}
CATEGORY_TITLES = {
    "basic_info": "Informação básica",
    "business_info": "Licença e comercial",
    "technical_features": "Funcionalidades e integração técnica",
    "market_positioning": "Riscos e recomendação",
}
NESTED_KEYS = {k for keys in CATEGORY_MAPPING.values() for k in keys}
INTERNAL = {"_source_file", "uncertain"}
DEFINED = {f["name"] for flist in FIELDS.values() for f in flist}


def aliases_for(cat):
    for keys in CATEGORY_MAPPING.values():
        if cat in keys:
            return keys
    return [cat]


def lookup(data, field, cat):
    """Topo -> chave da categoria -> qualquer dict aninhado."""
    if field in data:
        return data[field]
    for key in aliases_for(cat):
        sub = data.get(key)
        if isinstance(sub, dict) and field in sub:
            return sub[field]
    for v in data.values():
        if isinstance(v, dict) and field in v:
            return v[field]
    return None


def is_uncertain(value, field, uncertain):
    if field in uncertain or value is None or value == "":
        return True
    return "[uncertain]" in json.dumps(value, ensure_ascii=False)


def fmt(value):
    if isinstance(value, list):
        if all(isinstance(x, dict) for x in value) and value:
            return "<br>".join(" | ".join(f"**{k}**: {fmt(v)}" for k, v in d.items()) for d in value)
        items = [fmt(x) for x in value]
        if sum(len(i) for i in items) < 120:
            return ", ".join(items)
        return "<br>".join(f"• {i}" for i in items)
    if isinstance(value, dict):
        return "<br>".join(f"**{k}**: {fmt(v)}" for k, v in value.items())
    text = str(value).replace("|", "\\|").replace("\n", "<br>")
    return text


def slug(text):
    s = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    return re.sub(r"\s+", "-", s.strip())


def short(value, n, split=r"(?<=[.;])\s|\s-\s|:\s|\("):
    if value is None:
        return "—"
    text = str(value)
    text = re.split(split, text, maxsplit=1)[0].strip(" .;")
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


# Ordem dos ficheiros = ordem dos ids em outline.yaml
FILE_ORDER = [
    "PDFjs_6x_Mozilla", "EmbedPDF_PDFium_WASM", "PDFium_pypdfium2", "pdflib_PyPDFForm",
    "pikepdfqpdf_pypdf_pdfcpu", "Edicao_de_texto_existente", "PDF4QT", "Apache_PDFBox_3x",
    "OCRmyPDF_17_Tesseract_veraPDF", "PaddleOCR_3_RapidOCR_Windows_OCR", "Modelos_VLM_de_OCR",
    "Docling_MarkItDown_OpenDataLoader_PDF", "Conversao_Office", "LLM_local_RAG",
    "pyHanko_Cartao_de_Cidadao_CMD_CSC_EU_DSS", "Redacao_e_comparacao", "Shell_de_desktop_Tauri",
    "StirlingPDF_20", "Concorrentes_de_desktop", "Adobe_Acrobat_Studio_SDKs_comerciais",
]


def item_name(data, path):
    return lookup(data, "name", "basic_info") or path.stem


def main():
    files = sorted(RESULTS.glob("*.json"))
    loaded = []
    for p in files:
        d = json.loads(p.read_text(encoding="utf-8"))
        loaded.append((p, d))
    loaded.sort(key=lambda pd: FILE_ORDER.index(pd[0].stem) if pd[0].stem in FILE_ORDER else 99)

    out = [f"# Relatório técnico PYDEF — pesquisa profunda", "",
           f"> {OUTLINE['topic']}", "",
           f"Período pesquisado: {OUTLINE.get('time_range', '—')} · Itens: {len(loaded)} · "
           "Valores marcados como incertos foram omitidos.", "", "## Índice", ""]
    for i, (p, d) in enumerate(loaded, 1):
        name = item_name(d, p)
        role = short(lookup(d, "pydef_role", "market_positioning"), 40)
        sold = short(lookup(d, "can_be_sold", "business_info"), 40)
        lic = short(lookup(d, "license", "business_info"), 60, split=r"(?<=[.;])\s|\s\(")
        out.append(f"{i}. [{name}](#{slug(f'{i} {name}')}) - Papel: {role} | Vender: {sold} | Licença: {lic}")
    out.append("")

    for i, (p, d) in enumerate(loaded, 1):
        name = item_name(d, p)
        uncertain = set(d.get("uncertain", []) or [])
        out += ["---", "", f"## {i} {name}", ""]
        for cat, flist in FIELDS.items():
            rows = []
            for f in flist:
                v = lookup(d, f["name"], cat)
                if is_uncertain(v, f["name"], uncertain):
                    continue
                rows.append(f"| **{f['name']}** | {fmt(v)} |")
            if rows:
                out += [f"### {CATEGORY_TITLES.get(cat, cat)}", "", "| Campo | Valor |", "|---|---|", *rows, ""]

        extras = {}
        for k, v in d.items():
            if k in INTERNAL or k in NESTED_KEYS or k in DEFINED:
                continue
            extras[k] = v
        for k in NESTED_KEYS:
            sub = d.get(k)
            if isinstance(sub, dict):
                extras.update({kk: vv for kk, vv in sub.items() if kk not in DEFINED and kk not in INTERNAL})
        if extras:
            out += ["### Outras informações", ""]
            for k, v in extras.items():
                out.append(f"**{k}**: {fmt(v)}" if not isinstance(v, list) else f"**{k}**:")
                if isinstance(v, list):
                    out += [f"- {fmt(x)}" for x in v]
                out.append("")
        if uncertain:
            out += ["### Campos incertos (omitidos)", ""] + [f"- {u}" for u in sorted(uncertain)] + [""]

    (BASE / "report.md").write_text("\n".join(out), encoding="utf-8")
    print(f"report.md gerado com {len(loaded)} itens")


if __name__ == "__main__":
    main()
