# Relatório técnico PYDEF — pesquisa profunda

> PYDEF — app de desktop (UI web + Python) para substituir o Adobe Acrobat num escritório, com bibliotecas de licença permissiva (sem AGPL) para permitir venda futura. Plataforma principal: Windows.

Período pesquisado: desde 2025 · Itens: 20 · Valores marcados como incertos foram omitidos.

## Índice

1. [PDF.js / pdfjs-dist 6.x (Mozilla)](#1-pdfjs-pdfjs-dist-6x-mozilla) - Papel: USE | Vender: Yes | Licença: Apache-2.0
2. [EmbedPDF (PDFium WASM viewer SDK)](#2-embedpdf-pdfium-wasm-viewer-sdk) - Papel: OPTIONAL | Vender: Yes | Licença: MIT
3. [PDFium / pypdfium2](#3-pdfium-pypdfium2) - Papel: USE | Vender: Yes | Licença: pypdfium2: Apache-2.0 OR BSD-3-Clause
4. [pdf-lib (JS) + PyPDFForm (Python)](#4-pdf-lib-js-pypdfform-python) - Papel: USE WITH CONDITIONS | Vender: Yes | Licença: MIT
5. [pikepdf/qpdf + pypdf + pdfcpu (page-manipulation stack)](#5-pikepdfqpdf-pypdf-pdfcpu-page-manipulation-stack) - Papel: USE | Vender: Yes | Licença: pikepdf: MPL-2.0
6. [Editing existing PDF text (research track: PDFium FPDFText/edit API, content-stream rewriting with pikepdf/PDFBox, redact-and-redraw, subset fonts)](#6-editing-existing-pdf-text-research-track-pdfium-fpdftextedit-api-content-stream-rewriting-with-pikepdfpdfbox-redact-and-redraw-subset-fonts) - Papel: INVESTIGATE / BUILD IN PHASES | Vender: Yes | Licença: Technique
7. [PDF4QT (Pdf4QtEditor, Pdf4QtViewer, Pdf4QtDiff, Pdf4QtPageMaster, PdfTool CLI)](#7-pdf4qt-pdf4qteditor-pdf4qtviewer-pdf4qtdiff-pdf4qtpagemaster-pdftool-cli) - Papel: REFERENCE | Vender: Yes | Licença: MIT
8. [Apache PDFBox 3.x (pdfbox, fontbox, xmpbox, preflight, pdfbox-tools) - used as a Java sidecar](#8-apache-pdfbox-3x-pdfbox-fontbox-xmpbox-preflight-pdfbox-tools---used-as-a-java-sidecar) - Papel: OPTIONAL | Vender: Yes | Licença: Apache-2.0
9. [OCRmyPDF 17 + Tesseract 5.5 + veraPDF (OCR to PDF/A chain without Ghostscript)](#9-ocrmypdf-17-tesseract-55-verapdf-ocr-to-pdfa-chain-without-ghostscript) - Papel: USE as the default 'Scan & OCR / Save a… | Vender: Yes, with conditions | Licença: OCRmyPDF: MPL-2.0
10. [PaddleOCR 3 (PP-OCRv6) / RapidOCR / Windows native OCR (Windows.Media.Ocr and Windows AI TextRecognizer)](#10-paddleocr-3-pp-ocrv6-rapidocr-windows-native-ocr-windowsmediaocr-and-windows-ai-textrecognizer) - Papel: RapidOCR | Vender: Yes | Licença: PaddleOCR: Apache-2.0
11. [VLM OCR models: PaddleOCR-VL (1.0/1.5/1.6), olmOCR-2, dots.ocr (and dots.mocr), DeepSeek-OCR (1 and 2), GLM-OCR](#11-vlm-ocr-models-paddleocr-vl-101516-olmocr-2-dotsocr-and-dotsmocr-deepseek-ocr-1-and-2-glm-ocr) - Papel: OPTIONAL premium 'AI OCR / Smart Conver… | Vender: PaddleOCR-VL, olmOCR-2, DeepSeek-OCR/OC… | Licença: PaddleOCR-VL 1.0/1.5/1.6 weights and code: Apache-2.0
12. [Docling + MarkItDown + OpenDataLoader PDF](#12-docling-markitdown-opendataloader-pdf) - Papel: Docling | Vender: Yes | Licença: Docling: MIT
13. [Office conversion stack: LibreOffice headless (+ unoserver) + python-docx + pdfplumber / Camelot / img2table (+ openpyxl/XlsxWriter); pdf2docx explicitly avoided](#13-office-conversion-stack-libreoffice-headless-unoserver-python-docx-pdfplumber-camelot-img2table-openpyxlxlsxwriter-pdf2docx-explicitly-avoided) - Papel: USE | Vender: Yes, with conditions | Licença: LibreOffice: MPL-2.0
14. [Local LLM + RAG stack: llama.cpp (llama-server / llama-cpp-python) or Ollama or Microsoft Foundry Local; models Qwen3/Qwen3.5, Phi-4(-mini), Gemma 3/Gemma 4; vector store sqlite-vec or LanceDB](#14-local-llm-rag-stack-llamacpp-llama-server-llama-cpp-python-or-ollama-or-microsoft-foundry-local-models-qwen3qwen35-phi-4-mini-gemma-3gemma-4-vector-store-sqlite-vec-or-lancedb) - Papel: USE | Vender: Yes, with conditions | Licença: llama.cpp / ggml: MIT
15. [Digital signature stack: pyHanko (+ pyhanko-certvalidator, python-pkcs11) + Cartão de Cidadão via PKCS#11 (Autenticação.gov middleware) + Chave Móvel Digital SCMD signing service (AMA) + Cloud Signature Consortium (CSC) remote signing + EU DSS (validation reference)](#15-digital-signature-stack-pyhanko-pyhanko-certvalidator-python-pkcs11-cartão-de-cidadão-via-pkcs11-autenticaçãogov-middleware-chave-móvel-digital-scmd-signing-service-ama-cloud-signature-consortium-csc-remote-signing-eu-dss-validation-reference) - Papel: USE | Vender: Yes | Licença: pyHanko, pyhanko-certvalidator, pyhanko-cli: MIT
16. [Redaction and comparison stack: Presidio (PII detection, PT recognizers to be added) + compare-pdf (Node visual diff, as reference) + PDF4QT Diff / PdfTool (C++/Qt compare and redaction reference)](#16-redaction-and-comparison-stack-presidio-pii-detection-pt-recognizers-to-be-added-compare-pdf-node-visual-diff-as-reference-pdf4qt-diff-pdftool-cqt-compare-and-redaction-reference) - Papel: USE | Vender: Yes | Licença: Presidio
17. [Desktop shell options: Tauri 2 / PyTauri / Electron / pywebview + Windows packaging (PyInstaller, Nuitka, NSIS/MSI/MSIX) and code signing (Azure Artifact Signing)](#17-desktop-shell-options-tauri-2-pytauri-electron-pywebview-windows-packaging-pyinstaller-nuitka-nsismsimsix-and-code-signing-azure-artifact-signing) - Papel: USE | Vender: Yes | Licença: Tauri: MIT OR Apache-2.0
18. [Stirling-PDF (Stirling PDF 2.0, now 3.x) - open-core PDF editor/processor (web, desktop, server)](#18-stirling-pdf-stirling-pdf-20-now-3x---open-core-pdf-editorprocessor-web-desktop-server) - Papel: REFERENCE | Vender: With conditions | Licença: MIT for most of the repository
19. [Desktop PDF competitors: PDF24 Creator, PDF-XChange Editor, PDFgear, UPDF, Foxit PDF Editor, Okular, BentoPDF](#19-desktop-pdf-competitors-pdf24-creator-pdf-xchange-editor-pdfgear-updf-foxit-pdf-editor-okular-bentopdf) - Papel: REFERENCE | Vender: Not applicable as integration targets | Licença: PDF24 Creator: proprietary freeware
20. [Adobe Acrobat Studio (plus Acrobat Standard/Pro) and commercial PDF SDKs: Apryse (ex-PDFTron) and Nutrient (ex-PSPDFKit)](#20-adobe-acrobat-studio-plus-acrobat-standardpro-and-commercial-pdf-sdks-apryse-ex-pdftron-and-nutrient-ex-pspdfkit) - Papel: REFERENCE | Vender: Acrobat | Licença: All proprietary

---

## 1 PDF.js / pdfjs-dist 6.x (Mozilla)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | PDF.js / pdfjs-dist 6.x (Mozilla) |
| **category** | viewer (rendering, annotation editing, form filling, page organization; JS + WASM, runs inside WebView2/Chromium) |
| **maintainer** | Mozilla (Firefox built-in PDF viewer team; core maintainers include Calixte Denizet, Jonas Jenwald/Snuffleupagus, Tim van der Meij) plus community contributors |
| **latest_version** | v6.4.299 (2026-10-03). 6.x line: 6.0.227 (2026-05-30), 6.1.200 (2026-06-27, merge improvements), 6.2.108 (2026-07-28, digital-signature verification framework + fix for CVE-2026-16633), 6.3.289 (2026-08-29), 6.4.299 (2026-10-03). Page reorganize/extract/merge landed across 5.4.x-5.7.x (Dec 2025-Apr 2026). |
| **activity** | Very high: monthly releases, commits daily (last push 2026-10-24), ~54k GitHub stars, ~22.6M weekly npm downloads of pdfjs-dist. Ships inside Firefox (page reorganize in Firefox 150, merge in Firefox 151), so abandonment risk is negligible. Caveat: the roadmap follows Firefox needs; the generic viewer (web/) is a reference app, not a supported product, and new features are often off by default in the GENERIC build. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | Apache-2.0 |
| **license_scope** | All PDF.js code is Apache-2.0. Bundled third-party pieces: OpenJPEG WASM decoder (BSD-2-Clause), JBIG2 WASM decoder derived from PDFium (BSD-3-Clause), qcms color management (MIT), QuickJS WASM sandbox for form scripting (MIT), Brotli decoder (MIT), Adobe CMaps (BSD-3-Clause), standard fonts (Foxit fonts under Foxit's BSD-style license, Liberation Sans under SIL OFL-1.1). There are no model weights or runtime terms in pdfjs-dist; Firefox's local ML alt-text model exists only in the Firefox (MOZCENTRAL) build. |
| **license_obligations** | Ship the Apache-2.0 LICENSE text and keep copyright notices; mark files you modify (Apache-2.0 section 4); include the BSD/MIT notices of the WASM decoders, QuickJS and qcms, and the OFL text for Liberation fonts in the third-party notices screen/file. No copyleft, no dynamic-linking requirements, no user/revenue limits. Do not use Mozilla/Firefox trademarks or logos in the product. |
| **transitive_license_risk** | Low. No GPL/AGPL code in pdfjs-dist runtime files; build-time devDependencies are not shipped. Only check fonts/cmaps notices are included. |
| **license_change_history** | Apache-2.0 since the project's start (2011-2012); no changes. Mozilla-governed, very low risk of relicensing. |
| **can_be_sold** | Yes - can be embedded in a commercial closed-source product (attribution/notice only). |
| **cost** | Free (open source). No paid tier. |
| **business_model_reference** | Not a commercial product: non-profit Mozilla open source funded through Firefox. Competing commercial viewer SDKs (Apryse WebViewer, Nutrient/PSPDFKit, Foxit) sell per-seat/per-app licenses; PDF.js is the free baseline many of them are compared against. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | **render**: Yes - canvas rendering in a Web Worker, text layer for selection/search, annotation layer, thumbnails, printing; experimental HWA/WebGPU flags.<br>**annotate**: Yes - annotation editor: highlight and free-hand highlight, FreeText, ink drawing, stamp/image insertion (with alt text), comments with popups and a comment sidebar (enableComment); edits saved back into the PDF.<br>**page_ops**: Yes since 2025-2026 - thumbnail sidebar with move/reorder (drag), delete, copy/cut/paste with undo, extract selected pages to a new PDF, merge another PDF (via '+' button or dropping onto thumbnails), insert an image as a new page; outlines, links, attachments and AcroForms are carried across merge/reorganize. In the GENERIC build the flags enableSplitMerge/enableMerge default to false and must be enabled by the integrator.<br>**text_edit**: No editing of existing page text; only new FreeText annotations.<br>**forms**: Fill AcroForm fields (text, checkbox, radio, choice) with appearance generation and save; Acrobat-JS form scripting in a QuickJS sandbox; partial XFA rendering (enableXfa). No form-field creation/designer.<br>**signatures**: (a) Visual signature editor: drawn, typed or image signature placed as annotation (enableSignatureEditor; off by default in GENERIC). (b) Digital-signature verification UI and API (getSignatures/getSignatureData, Signature Properties panel) since 6.2.108, initial off-by-default version; in Firefox it verifies via NSS, but the GENERIC build ships no verifier (createSignatureVerifier returns null) - the integrator must implement verify(signature). Revocation checking not yet implemented. No digital signing.<br>**ocr**: No.<br>**conversion**: No (PDF only; save/print).<br>**compare**: No.<br>**redaction**: No. |
| **text_edit_depth** | None - only overlay via FreeText annotations; no content-stream text replacement, no reflow, no subset-font handling. |
| **redaction_type** | None - PDF.js has no redaction; any black box drawn with annotation tools would be a visual overlay only. Real redaction must come from the Python backend (e.g. pypdfium2/pikepdf-based removal) or EmbedPDF's PDFium runtime. |
| **compare_capability** | None. |
| **ai_capabilities** | Only in Firefox: local ML alt-text suggestion for images added to a PDF (Firefox ML, MOZCENTRAL build). pdfjs-dist GENERIC ships a no-op/fake ML manager - no summarization, Q&A, translation or entity extraction. The text layer/PdfTextExtractor can feed an external AI service built by PYDEF. |
| **standards_compliance** | Renders ISO 32000-1/32000-2 content broadly (plus partial XFA). Saves annotation/form changes via incremental update (writer.js incrementalUpdate), which keeps earlier signed revisions intact; reorganize/merge produces a new document. Signature verification parses CMS/PKCS#7 signatures and reports byte-range coverage and modifications after signing, but without revocation it is not PAdES/eIDAS-grade validation. No PDF/A or PDF/UA validation or generation. |
| **pt_eid_integration** | None natively. Feasible pattern: implement createSignatureVerifier() in PYDEF to call a Python backend (pyHanko, MIT) that validates PAdES and checks EU trusted lists; Cartao de Cidadao / CMD signing must be done in the Python backend, with PDF.js only displaying the result. |
| **language_support_pt** | UI localized via Fluent with pt-PT and pt-BR locales; renders and searches Portuguese text correctly. No OCR/NER (not applicable). |
| **language** | JavaScript (ES modules) with TypeScript typings; WASM for JPX/JBIG2/qcms/QuickJS. No Python binding (use from the web UI layer). |
| **windows_support** | Platform-independent: runs in WebView2 (Edge/Chromium, preinstalled on Windows 11) on x64 and arm64, or in Electron/Tauri/pywebview. Modern builds require recent JS features; a legacy build is provided for older engines. |
| **api_maturity** | Core display API (getDocument, render, getTextContent, annotationStorage, saveDocument) is mature and widely used. The viewer components and especially the annotation editor/page-organization/signature APIs are internal to web/ and change between releases; customization usually means forking or wrapping the reference viewer. Documentation is limited (examples + JSDoc); behavior is learned from source. |
| **process_model** | In-process in the WebView: main thread for UI, Web Worker for parsing/rendering; form scripts sandboxed in QuickJS WASM. No native code, no thread-safety concerns for the host; Python backend communicates via the app bridge. |
| **model_footprint** | N/A (no models in pdfjs-dist). |
| **inference_runtime** | N/A (Firefox ML exists only inside Firefox). |
| **offline_privacy** | 100% local processing; no telemetry in pdfjs-dist (telemetry hooks exist only in the Firefox build). GDPR-friendly. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | Memory-safe JS reduces RCE risk but JS-injection bugs occur: CVE-2024-4367 (FontMatrix arbitrary JS, fixed 4.2.67) and CVE-2026-16633 (arbitrary JS execution when enableScripting is on without CSP, CVSS4 8.6, fixed 6.2.108, advisory GHSA-hq66-cqwq-w95j). 6.4.299 fixed a CPU DoS in text-field auto-sizing; viewer.html now ships a Content-Security-Policy. Fix cadence is fast (monthly). For PYDEF: pin >= 6.2.108, set a strict CSP, keep isEvalSupported=false, and consider enableScripting=false. |
| **build_vs_buy_score** | Low effort for Reader+ (view/search/print, annotate, comments, fill forms, drawn signatures, reorganize/merge/extract): mostly configuration, flag enabling and theming. Medium for a production signature-verification panel (custom verifier backed by pyHanko). High for anything beyond (redaction, text editing) - not provided. |
| **pydef_role** | USE - recommended default front-end viewer for the 'Reader+' tier. Coverage check against Reader+: viewing/search/print (yes), annotations and comments (yes), AcroForm filling (yes), drawn/typed signatures (yes, flag), page reorganize/delete/extract/merge/insert image page (yes since 5.4-6.x, flags), signature validation display (yes, but PYDEF must supply the verifier via Python/pyHanko and EU trusted lists). Not covered and must come from other components: real redaction, text editing, OCR (OCRmyPDF + pypdfium2), digital signing with Cartao de Cidadao/CMD (pyHanko), compare. Apache-2.0 with Mozilla backing makes it the lowest-risk choice; pin versions and wrap the viewer to isolate internal API churn. Keep EmbedPDF as the alternative if in-viewer true redaction and identical PDFium rendering become priorities. |

### Outras informações

**sources**:
- https://github.com/mozilla/pdf.js/releases (v5.4.x - v6.4.299 release notes)
- https://github.com/mozilla/pdf.js/pull/21247 (Digital Signature and Certificate verification, merged 2026-06-30, off by default)
- https://github.com/mozilla/pdf.js/blob/master/web/external_services.js (GENERIC build has no portable signature verifier)
- https://github.com/mozilla/pdf.js/blob/master/web/app_options.js (enableSplitMerge, enableMerge, enableComment, enableSignatureEditor, enableSignatureVerification defaults)
- https://github.com/mozilla/pdf.js/tree/master/external (openjpeg, jbig2, qcms, quickjs, brotli, standard_fonts licenses)
- https://aphnetworks.com/news/31615-firefox-150-turns-its-pdf-viewer-real-pdf-editor
- https://itsfoss.com/firefox-pdf-merge.md
- https://advisories.gitlab.com/npm/pdfjs-dist/CVE-2026-16633/
- https://www.wiz.io/vulnerability-database/cve/cve-2026-16633
- https://www.npmjs.com/package/pdfjs-dist

### Campos incertos (omitidos)

- accuracy_benchmark
- limitations
- packaging_footprint

---

## 2 EmbedPDF (PDFium WASM viewer SDK)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | EmbedPDF (PDFium WASM viewer SDK) |
| **category** | viewer (rendering, annotation, true redaction, forms, page operations; PDFium compiled to WASM) |
| **maintainer** | CloudPDF LTD (company behind the CloudPDF product); lead developer Bob Singor (~2,550 of the commits), small set of contributors and corporate sponsors. |
| **latest_version** | Stable: v2.15.1 (2026-09-16, MIT, v2 branch). Next major: v3.0.0-next.15 pre-release (2026-10-14, Apache-2.0); README warns v3 is not yet recommended for production. |
| **activity** | Very active: releases every few weeks, pushes daily (last 2026-10-23), ~4.6k stars, ~250 open issues, ~387k weekly npm downloads of @embedpdf/engines. Risk: strong dependence on one lead developer and on CloudPDF's open-core strategy; large v2->v3 rewrite in progress. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | MIT (v2.x releases on npm, e.g. 2.15.1); Apache-2.0 (v3 / main branch since 2026-07-20), except cloudpdf/server which is FCL-1.0-ALv2. |
| **transitive_license_risk** | Low for the browser SDK: no GPL/AGPL dependencies found; PDFium fork is permissive. The only non-permissive component is the FCL-licensed CloudPDF server, which PYDEF does not need. Verify font packages and any CDN-fetched assets. |
| **license_change_history** | Initial commit Jan 2025 under MIT; relicensed to Apache-2.0 on 2026-07-20; former 'EE' browser packages opened as Apache-2.0 on 2026-07-26; repo restructured with FCL server in Aug 2026. Shows an active open-core company: moderate risk that future premium features land in FCL/commercial parts; already-released MIT/Apache versions stay usable. |
| **can_be_sold** | Yes - the viewer SDK (v2 MIT or v3 Apache-2.0) can be embedded in a sold product. Not the CloudPDF server (FCL). |
| **cost** | Free for the SDK; optional sponsorship; CloudPDF server/SaaS requires a paid license. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **text_edit_depth** | None in the stable release (overlay via FreeText/stamps only); no content-stream text replacement or reflow; subset-font handling not addressed. |
| **compare_capability** | None. |
| **ai_capabilities** | @embedpdf/ai: ONNX-based pipelines for document layout detection (PP-DocLayoutV3) and table-structure recognition (Table Transformer), in browser and Node, through plugin-ai-manager/plugin-layout-analysis. No summarization, Q&A, translation or entity extraction. |
| **language** | TypeScript/JavaScript; PDFium compiled to WASM (Emscripten); native runtime build for Node (used by CloudPDF server). No Python binding. |
| **windows_support** | Architecture-independent in WebView2/Chromium (x64 and arm64) or Electron/Tauri; requires WASM + Web Workers. |
| **api_maturity** | v2: plugin architecture, headless hooks and ready-made viewer, decent docs at embedpdf.com, but younger than PDF.js and with frequent minor releases. v3: major redesign (core-*, plugin/*, cloudpdf/*) in pre-release with breaking changes. |
| **process_model** | In-process in the WebView; PDFium WASM runs in a dedicated Web Worker (PDFium is not thread-safe, so one engine per worker). Optional remote engine (CloudPDF) - not wanted for PYDEF. |
| **inference_runtime** | ONNX Runtime (onnxruntime-web in browser, onnxruntime-node). |
| **accuracy_benchmark** | N/A (no published benchmarks for the layout/table models within EmbedPDF). |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | No EmbedPDF-specific CVEs found; inherits PDFium memory-safety bugs (e.g. Chrome 149/151 PDFium use-after-free CVE-2026-11303..11307, CVE-2026-17875, CVE-2026-18012), mitigated by the WASM sandbox and worker isolation. Risk: a downstream fork must merge upstream fixes promptly; cadence of security syncs not documented. SECURITY.md present. |
| **limitations** | v3 not production-ready; v2 will become legacy; single lead developer; open-core licensing shifts; no OCR, no compare, no existing-text editing; CDN/HF fetches by default; WASM memory limits on very large PDFs; custom PDFium fork diverges from upstream (behavior and security lag). |
| **build_vs_buy_score** | Low-to-medium: gives in-viewer true redaction, page ops and forms without building them; integration with a Python backend requires an adapter. Building equivalent PDFium-WASM redaction in-house would be high effort. |
| **pydef_role** | OPTIONAL (strong alternative / complement to PDF.js). Use pinned v2.15.x (MIT) if PYDEF wants in-viewer true redaction, page operations and the same PDFium engine as the Python backend (pypdfium2) for identical rendering and coordinates; re-evaluate v3 (Apache-2.0, digital signing/validation) when it reaches stable. Run a pilot comparing PDF.js and EmbedPDF on office documents; keep the redaction authority server-side in Python for auditability. Self-host fonts/models and never use the FCL CloudPDF server. |

### Outras informações

**sources**:
- https://github.com/embedpdf/embed-pdf-viewer (README, LICENSE, LICENSING.md, commit history of LICENSE)
- https://github.com/embedpdf/embed-pdf-viewer/releases (v2.15.1, v3.0.0-next.15)
- https://github.com/embedpdf/runtime (PDFium fork; public/epdf_redact.h)
- https://www.embedpdf.com/docs/react/headless/plugins/plugin-redaction
- https://www.embedpdf.com/docs/react/headless/plugins/plugin-signature
- https://github.com/embedpdf/embed-pdf-viewer/blob/v2/packages/engines/src/lib/pdfium/engine.ts
- https://github.com/embedpdf/embed-pdf-viewer/blob/v2/packages/ai/src/lib/runtime/model-registry.ts
- https://www.npmjs.com/package/@embedpdf/pdfium

### Campos incertos (omitidos)

- business_model_reference
- capabilities
- language_support_pt
- license_obligations
- license_scope
- model_footprint
- offline_privacy
- packaging_footprint
- pt_eid_integration
- redaction_type
- standards_compliance

---

## 3 PDFium / pypdfium2

### Informação básica

| Campo | Valor |
|---|---|
| **name** | PDFium / pypdfium2 |
| **category** | engine (rendering, text extraction, page and page-object manipulation; Python binding) |
| **maintainer** | PDFium: Google (Chromium team), upstream at pdfium.googlesource.com; prebuilt binaries: bblanchon/pdfium-binaries (MIT build scripts); pypdfium2: pypdfium2-team (lead maintainer geisserml/mara004). |
| **latest_version** | pypdfium2 5.14.0 (2026-10-04, PDFium pin chromium/8076); previous 5.13.0 (2026-08-13), 5.12.1 (2026-07-17). PDFium binaries chromium/8111 (2026-10-19) via pdfium-binaries (weekly builds). |
| **activity** | pypdfium2: roughly monthly releases, ~20.7M PyPI downloads/week (dependency of OCRmyPDF 17, docTR, Docling and many RAG/OCR tools), ~840 stars; small team (bus-factor risk, but heavy ecosystem reliance). PDFium: continuous upstream development tied to Chrome releases; pdfium-binaries publishes weekly. Abandonment risk low. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | pypdfium2: Apache-2.0 OR BSD-3-Clause; PDFium: BSD-3-Clause (some parts Apache-2.0); pdfium-binaries scripts: MIT. |
| **license_obligations** | Ship PDFium's LICENSE and all BUILD_LICENSES texts with the binary distribution (wheels already include them); FreeType FTL requires a credit line in documentation ('Portions of this software are copyright The FreeType Project'); Apache/BSD notices for pypdfium2. No copyleft, no linking restrictions, no user/revenue limits. |
| **transitive_license_risk** | Low. No GPL/AGPL in the default wheels. Important contrast: PyMuPDF/MuPDF (AGPL) and Ghostscript (AGPL) are avoided; OCRmyPDF 17 (MPL-2.0) can use pypdfium2 as rasterizer so Ghostscript is no longer strictly required. |
| **license_change_history** | Stable permissive licensing for years (PDFium BSD since open-sourcing in 2014); no changes; very low risk. |
| **can_be_sold** | Yes - permissive; include notices. |
| **cost** | Free. |
| **business_model_reference** | Not a commercial product. Commercial PDFium-based SDKs (Foxit, which donated PDFium's origins; various .NET wrappers) sell support/extended features; pypdfium2 is community-run. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | **render**: Yes - high-fidelity rendering (same engine as Chrome) to PIL/NumPy bitmaps, with forms/annotations rendering, grayscale, crop/rotation, scale; fast and suitable for thumbnails, previews and OCR rasterization.<br>**annotate**: Raw API (FPDFAnnot_*): create/read/modify annotations (highlight, ink, square, text, stamp...), set appearance streams; few high-level helpers.<br>**page_ops**: Yes - import/merge pages (FPDF_ImportPages), delete, move (FPDF_MovePages), rotate, new pages, N-up (FPDF_ImportNPagesToOne), save as copy (incremental flag available).<br>**text_edit**: Page-object level: create text objects with loaded fonts, change text of existing text objects (FPDFText_SetText), remove/transform objects, regenerate content stream.<br>**forms**: Read fields; set values via annotation/form APIs and form-fill environment; render forms; flatten (FPDFPage_Flatten); XFA only with V8/XFA builds.<br>**signatures**: Read-only: enumerate signature objects (contents, byte range, sub-filter, reason, signing time, DocMDP permission). No signing, no validation.<br>**ocr**: No (used as the rasterizer feeding Tesseract in OCRmyPDF 17).<br>**conversion**: PDF to images only.<br>**compare**: No (building block for visual/text diffs).<br>**redaction**: No built-in redaction API. |
| **text_edit_depth** | Content-stream object replacement (not reflow): text objects can be replaced or re-texted, but existing subset fonts often lack needed glyphs, so edited text needs a newly embedded font and manual positioning; no paragraph reflow. |
| **redaction_type** | None built in. A real-removal implementation can be built on page-object APIs (remove text/image/path objects intersecting the area, regenerate content), but partial-glyph splitting and image pixel erasure need custom code; metadata/XMP cleanup should be done with pikepdf. |
| **compare_capability** | None; provides rendering and text-with-coordinates to build visual and text diffs. |
| **ai_capabilities** | None (commonly used as the PDF loader/rasterizer for AI/OCR pipelines such as Docling, docTR, OCRmyPDF). |
| **standards_compliance** | Broad ISO 32000 parsing/rendering incl. many PDF 2.0 features; no PDF/A or PDF/UA validation/generation; no PAdES/eIDAS; can read signature dictionaries only. |
| **pt_eid_integration** | None (combine with pyHanko for Cartao de Cidadao/CMD signing). |
| **language_support_pt** | N/A for NLP; Unicode text extraction handles Portuguese diacritics correctly. |
| **language** | C++ core; Python via pypdfium2 (ctypes, helpers + raw API). Other bindings: Rust (pdfium-render), .NET, JS/WASM (EmbedPDF runtime, @hyzyla/pdfium). |
| **windows_support** | Official wheels for win_amd64, win_arm64 and win32 (~3.7-3.9 MB each, 5.14.0); no compiler needed. |
| **api_maturity** | Helpers (PdfDocument, PdfPage, PdfTextPage, PdfImage, page objects, attachments, bookmarks) are well documented on readthedocs; anything else is the raw C API via ctypes, which is powerful but low-level and memory-management sensitive. Breaking changes occur across majors (v4 -> v5); many PDFium APIs are 'experimental' tier upstream, so pypdfium2 pins binaries for ABI safety. |
| **process_model** | In-process via ctypes. PDFium is not thread-safe: no concurrent calls even on different documents - use a global lock or a process pool. A malformed PDF that crashes PDFium kills the host process, so running it in a worker/sidecar process is advisable for untrusted files. |
| **model_footprint** | N/A. |
| **inference_runtime** | N/A. |
| **offline_privacy** | 100% local, no network access or telemetry. |
| **accuracy_benchmark** | N/A (engine). Used as default rasterizer in OCRmyPDF 17 (--rasterizer auto prefers pypdfium). |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | PDFium has a steady stream of memory-safety CVEs found via Chrome fuzzing, e.g. use-after-free CVE-2026-11303..11307 (fixed Chrome 149, June 2026) and CVE-2026-17875/CVE-2026-18012 (fixed Chrome 151, July 2026). Upstream fixes are fast, pdfium-binaries rebuilds weekly, but pypdfium2 releases pin a specific build (5.14.0 pins 8076), so there is lag; outside Chrome's sandbox there is no isolation. 5.14.0 also hardened buffer-reader input handling. Mitigation: track releases, process isolation for untrusted PDFs. |
| **limitations** | No signing/validation, no OCR, no redaction, no encryption on save, limited high-level annotation/form helpers, not thread-safe, text editing limited by fonts, XFA only in V8 builds, ABI-sensitive raw API; process crash on engine faults. |
| **build_vs_buy_score** | Low effort for rendering, text extraction, page operations and thumbnails; medium for annotations/forms through raw API; high for true redaction and text editing built on page objects. |
| **pydef_role** | USE - core Python engine of PYDEF and the permissive replacement for PyMuPDF: page rendering (thumbnails, previews, print rasterization), text extraction with coordinates, page reorganization/merge/split server-side, page-object operations (stamps, images, watermarks, foundation for real redaction), and rasterizer for OCRmyPDF 17 so Ghostscript (AGPL) is not needed. Pair with pikepdf (MPL-2.0) for structural edits/encryption/metadata and pyHanko (MIT) for PAdES signatures. Run inside a worker process with a lock/pool; keep the same PDFium family as EmbedPDF if that viewer is chosen for consistent rendering. |

### Outras informações

**sources**:
- https://github.com/pypdfium2-team/pypdfium2/releases/tag/5.14.0
- https://github.com/pypdfium2-team/pypdfium2#licensing and REUSE.toml, BUILD_LICENSES/
- https://pypdfium2.readthedocs.io/en/stable/python_api.html#incompatibility-with-threading
- https://pypi.org/project/pypdfium2/5.14.0/ (Windows wheels)
- https://github.com/bblanchon/pdfium-binaries/releases
- https://ocrmypdf.readthedocs.io/en/latest/releasenotes/version17.html
- https://bugzilla.redhat.com/show_bug.cgi?id=2485271 (CVE-2026-11304 PDFium UAF)
- https://app.opencve.io/cve/CVE-2026-17875
- https://pypistats.org/packages/pypdfium2

### Campos incertos (omitidos)

- license_scope
- packaging_footprint

---

## 4 pdf-lib (JS) + PyPDFForm (Python)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | pdf-lib (JS) + PyPDFForm (Python) |
| **category** | forms/creation libraries (AcroForm fill and creation, image/drawn-signature embedding, PDF generation) |
| **maintainer** | pdf-lib: Andrew Dillon (Hopding) - upstream dormant; maintained forks: @cantoo/pdf-lib (Cantoo) and @pdfme/pdf-lib (pdfme). PyPDFForm: Jinge Li (chinapandaman), single maintainer. |
| **latest_version** | pdf-lib 1.17.1 (2021-11-06, no release since); @cantoo/pdf-lib 2.11.1 (Sept 2026); @pdfme/pdf-lib 6.2.8 (Oct 2026). PyPDFForm 6.0.1 (2026-10-15), 6.0.0 (2026-10-10), 5.6.0 (2026-09-12). |
| **activity** | pdf-lib upstream: unmaintained (last push 2024-07, ~320 open issues) but still ~12.6M weekly npm downloads; @cantoo/pdf-lib ~1M weekly and actively maintained for Cantoo's product needs. PyPDFForm: very active (monthly releases, 1.2k stars, ~27k weekly downloads), frequent majors (v3 2025-05, v4 2025-11, v6 2026-10); single-maintainer risk. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | MIT (pdf-lib, @cantoo/pdf-lib, @pdfme/pdf-lib, PyPDFForm) |
| **license_scope** | Code only, no models/runtime terms. pdf-lib optional @pdf-lib/fontkit (MIT). PyPDFForm runtime deps: pypdf (BSD-3-Clause), pikepdf (MPL-2.0, bundles qpdf Apache-2.0), reportlab (BSD-3-Clause), Pillow (MIT-CMU/HPND), fonttools (MIT), cryptography (Apache-2.0 OR BSD-3-Clause); CLI extras typer, jsonschema, PyYAML (MIT). |
| **license_obligations** | Keep MIT notices; Apache/BSD notices for deps; MPL-2.0 (pikepdf) is file-level copyleft - only modified pikepdf source files would have to be published, unmodified use just requires notice and source availability of MPL files; include qpdf, Pillow, ReportLab notices. No user/revenue limits. |
| **transitive_license_risk** | Low. No GPL/AGPL in the dependency trees; MPL-2.0 pikepdf is weak copyleft and commercial-friendly. |
| **license_change_history** | No license changes; MIT from inception for both. Low risk. |
| **can_be_sold** | Yes. |
| **cost** | Free. |
| **business_model_reference** | Community open source; no commercial tiers (pdfme offers a separate template product; Cantoo maintains its fork for its own edtech app). |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | **render**: No (neither library renders).<br>**annotate**: pdf-lib: draw text/shapes/images/SVG paths onto pages (content, not annotations), basic annotations via low-level API. PyPDFForm: 'Annotate PDFs' guide (adds annotations), draw text/images/lines.<br>**page_ops**: pdf-lib: create, copy/insert/remove pages, merge/split documents. PyPDFForm: merge PDFs, extract pages.<br>**text_edit**: No editing of existing text (only new drawn text).<br>**forms**: pdf-lib: create and fill text, checkbox, radio, dropdown, option list, button fields; set fonts, update appearances, flatten form. PyPDFForm: inspect fields (JSON schema), fill text/checkbox/radio/dropdown/signature/image fields, create fields (text, checkbox, radio, dropdown, signature, image), restyle fields, read-only flags, embed form JavaScript; CLI create/inspect/update/fill with YAML/JSON data.<br>**signatures**: Visual only: embed a drawn signature as PNG/JPEG (pdf-lib drawImage; PyPDFForm fills signature/image fields with images) and create empty signature fields. No cryptographic signing or validation in either.<br>**ocr**: No.<br>**conversion**: No (PDF generation from code only).<br>**compare**: No.<br>**redaction**: No. |
| **text_edit_depth** | None - overlay drawing only. |
| **redaction_type** | None. |
| **compare_capability** | None. |
| **ai_capabilities** | None. |
| **pt_eid_integration** | None; can prepare empty signature fields to be signed later by pyHanko with Cartao de Cidadao/CMD. |
| **language_support_pt** | pdf-lib standard fonts use WinAnsi encoding, which covers Portuguese accented letters (a-tilde, c-cedilla, etc.); other Unicode needs an embedded TTF via fontkit. PyPDFForm's built-in appearance generator (qpdf-based) is limited to ASCII, single-line text and no alignment - Portuguese accents require need_appearances=True (viewer generates) or registered fonts and must be tested. |
| **language** | pdf-lib: TypeScript/JavaScript (browser, Node, Deno; usable in the PYDEF web UI). PyPDFForm: Python >= 3.11 (6.x). |
| **api_maturity** | pdf-lib: clean, well-documented, stable API, but frozen with known unfixed bugs upstream; forks keep API compatibility. PyPDFForm: good mkdocs documentation and CLI, but frequent breaking majors and security fixes only for the latest version; v6 silently ignores removed kwargs (flatten, preserve_metadata). |
| **process_model** | pdf-lib: in-process in the WebView (main thread or Web Worker). PyPDFForm: in-process Python library (or CLI subprocess); document objects are per-instance, no shared native state. |
| **model_footprint** | N/A. |
| **inference_runtime** | N/A. |
| **offline_privacy** | 100% local, no telemetry. |
| **accuracy_benchmark** | N/A. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **limitations** | pdf-lib: upstream unmaintained, cannot open encrypted PDFs (forks add encryption), no incremental save, no rendering/text extraction, limited rich-text and complex-field support. PyPDFForm: ASCII-only generated appearances, no true flattening since v6 (readonly only), no crypto signatures, depends on viewer appearance regeneration, frequent API breaks, single maintainer. |
| **build_vs_buy_score** | Low - mature free libraries cover filling, field creation and drawn-signature placement; medium effort for a visual form-designer UI on top. |
| **pydef_role** | USE WITH CONDITIONS. PyPDFForm: backend engine for batch/template form filling, field creation (including signature/image fields) and CLI automation - verify Portuguese text appearance (use need_appearances or registered fonts) and flatten via pypdfium2 (FPDFPage_Flatten) if required. pdf-lib: optional in the web UI for client-side PDF generation and drawn-signature image stamping - prefer the maintained @cantoo/pdf-lib fork. Never use either on documents that already carry digital signatures (full rewrite breaks them); use incremental writers (pyHanko/pikepdf incremental, PDF.js save) instead. Real digital signing must come from pyHanko. |

### Outras informações

**sources**:
- https://github.com/Hopding/pdf-lib (last release v1.17.1, 2021-11-06)
- https://github.com/cantoo-scribe/pdf-lib (actively maintained fork, encryption/SVG/XFA helpers)
- https://www.npmjs.com/package/@pdfme/pdf-lib
- https://github.com/chinapandaman/PyPDFForm/releases (v6.0.0, v6.0.1)
- https://chinapandaman.github.io/PyPDFForm/v6.0/ and /v6.0/fill/
- https://github.com/chinapandaman/PyPDFForm/blob/master/docs/news/2026-10-14.md (migration 5.6 -> 6.0, capability boundaries)
- https://github.com/chinapandaman/PyPDFForm/blob/master/docs/basic.md (appearance stream limits: ASCII only)
- https://pypi.org/project/PyPDFForm/ (dependencies)
- https://api.npmjs.org/downloads/point/last-week/pdf-lib

### Campos incertos (omitidos)

- packaging_footprint
- security_posture
- standards_compliance
- windows_support

---

## 5 pikepdf/qpdf + pypdf + pdfcpu (page-manipulation stack)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | pikepdf/qpdf + pypdf + pdfcpu (page-manipulation stack) |
| **category** | Engine (structural PDF manipulation: merge, split, rotate, optimize, encrypt/decrypt, repair, validate). No rendering. |
| **maintainer** | pikepdf: James R. Barlow (also maintainer of OCRmyPDF). qpdf: Jay Berkenbilt with co-maintainer m-holger (qpdf GitHub org). pypdf: py-pdf GitHub organization (Martin Thoma, stefan6419846 and contributors). pdfcpu: Horst Rutter (hhrutter) and contributors (pdfcpu GitHub org). |
| **activity** | All four are very active in 2025-2026. pikepdf shipped roughly 17 minor releases in 2026 alone (10.1 in January to 10.17 in October) with Windows ARM64 wheels added in 10.16 and free-threaded CPython wheels since 10.8. qpdf releases a few times per year (12.3.x, 12.4.0/12.4.1/12.4.2 in 2026) with official Windows x64 and arm64 binaries. pypdf releases very frequently (6.6 in January 2026 to 6.21.2 in October 2026), driven largely by a long stream of DoS-hardening security advisories. pdfcpu (about 8.9k GitHub stars) went through v0.11 (early 2026) to v0.16.x (Sep-Oct 2026) with a redesigned Go API and multiple security releases. Abandonment risk is low for qpdf/pikepdf/pypdf; moderate for pdfcpu (essentially single lead maintainer, README historically labelled it alpha, API breaking changes in v0.16). |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | pikepdf: MPL-2.0. qpdf: Apache-2.0 (since 7.0; older versions Artistic-2.0). pypdf: BSD-3-Clause. pdfcpu: Apache-2.0. |
| **license_scope** | Code-only libraries; no models or runtime terms. pikepdf binary wheels bundle qpdf (Apache-2.0), libjpeg-turbo (IJG/BSD-3/zlib) and, on Windows, OpenSSL (Apache-2.0 for 3.x) and zlib; since 10.12 the wheels include the third-party license files. pypdf optional extras pull cryptography (Apache-2.0/BSD) or pycryptodome (BSD/Public domain), Pillow (MIT-CMU) for images. pdfcpu is a single static Go binary; Go standard library is BSD-3; its Go module deps (golang.org/x/*, hhrutter libs) are BSD/Apache. |
| **license_obligations** | Apache-2.0 (qpdf, pdfcpu, OpenSSL): ship LICENSE and any NOTICE text, state modifications. MPL-2.0 (pikepdf): file-level copyleft only - using unmodified pikepdf inside a proprietary app is fine; if you modify pikepdf source files you must make those modified files available under MPL-2.0; include license notice. BSD-3 (pypdf): keep copyright notice and disclaimer, no endorsement use of names. libjpeg-turbo/IJG: attribution in documentation. No user/revenue limits. |
| **transitive_license_risk** | Low. None of the four depends on Ghostscript, MuPDF/PyMuPDF, Poppler or iText. Watch-outs: pikepdf's optional features (e.g. some docs/examples) may suggest Pillow or lxml (both permissive); pypdf 'full' extra is permissive; avoid pairing with PyMuPDF/pdf2image(Poppler GPL) for rendering. pdfcpu has no cgo deps. |
| **license_change_history** | qpdf moved from Artistic-2.0 to Apache-2.0 in 2017 (v7.0). pypdf (successor of PyPDF2) has always been BSD-3. pikepdf has been MPL-2.0 since its early releases. pdfcpu has always been Apache-2.0. No signs of planned relicensing; risk of a future license change is low for all four (community projects without a commercial owner). |
| **can_be_sold** | Yes (with attribution conditions; MPL-2.0 file-level copyleft only applies to modified pikepdf files). |
| **cost** | Free (open source). No commercial editions. |
| **business_model_reference** | N/A (community open source, donations/sponsorship only). |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **text_edit_depth** | None as a feature. pikepdf (and qpdf) allow token-level content-stream parsing and rewriting, which is the foundation for in-stream text replacement or true redaction, but font encoding/subset handling must be implemented by the application. |
| **compare_capability** | None. |
| **ai_capabilities** | None. |
| **standards_compliance** | qpdf/pikepdf read and write PDF 1.x and PDF 2.0 (ISO 32000-2) structures including AES-256 R6 encryption; pikepdf 10.14+ ships a pikepdf.pdfa module and 10.15 expanded PDF/A-3 attachments support - these are metadata/structure helpers, not a full PDF/A converter or validator (use veraPDF for validation). pdfcpu validates against ISO 32000-1 and has basic PDF 2.0 validation; no PDF/A or PDF/UA validation. pypdf has no conformance validation. None generate PAdES signatures. |
| **pt_eid_integration** | None. Signature creation (Cartao de Cidadao, CMD/SCMD, CSC) must come from another component (e.g. pyHanko or a Java/DSS sidecar); pikepdf must not rewrite signed files except via incremental update by the signing component. |
| **language_support_pt** | Not applicable (no linguistic processing). Unicode file names and metadata are handled correctly. |
| **language** | pikepdf: Python with C++ (pybind11) extension over qpdf (C++17, also has a C API and qpdf CLI). pypdf: pure Python. pdfcpu: Go library + CLI. |
| **windows_support** | pikepdf: official wheels for win_amd64 and win_arm64 (CPython 3.11-3.15 incl. free-threaded and abi3 for 3.14). qpdf: official Windows x64 (mingw/msvc) and, since 12.4.2, Windows arm64 binaries; also vcpkg. pypdf: any platform with Python 3.9+. pdfcpu: prebuilt Windows x86_64/arm64 binaries on GitHub releases and winget package; v0.16 requires Go 1.26+ to build. |
| **api_maturity** | qpdf: very mature, stable C++ API and well-documented CLI/JSON job interface. pikepdf: mature, Pythonic, well documented (readthedocs), with deprecation schedule (implicit conversion mode removed by v13; Page.images deprecated); new exception hierarchy (PikepdfError) in 10.13. pypdf: stable 6.x API, good docs, many examples, frequent bug fixes; strict vs non-strict parsing modes. pdfcpu: rich CLI and Go API but v0.16 redesigned the API (contexts, progress) and config model - expect breaking changes until 1.0. |
| **process_model** | pikepdf and pypdf run in-process in the Python backend. pikepdf releases the GIL in heavy operations and since 10.18 fixed free-threaded data races; concurrent modification of the same Pdf object still requires a lock (use one Pdf per worker). pypdf is pure Python (GIL-bound, slower on big files). pdfcpu is best used as a sidecar CLI (subprocess with JSON output) - avoids cgo; could also be built as a c-shared DLL but not officially supported. qpdf CLI can also be used as a sidecar for batch jobs. |
| **model_footprint** | Not applicable (no AI/OCR models). |
| **inference_runtime** | Not applicable. |
| **offline_privacy** | 100% local; no telemetry in any of the four libraries. |
| **accuracy_benchmark** | Not applicable (no benchmark for structural manipulation). Robustness: qpdf/pikepdf are widely regarded as the strongest open-source repair tools; pypdf documentation itself recommends pikepdf/qpdf for repair-heavy work. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | pypdf: very high advisory volume - dozens of DoS advisories (infinite loops, unbounded memory/CPU) in 2026 alone (e.g. CVE-2026-22690/22691 fixed 6.6.0, CVE-2026-24688 fixed 6.6.2, CVE-2026-27026 fixed 6.7.1, CVE-2026-27628 fixed 6.7.2, CVE-2026-41168 fixed 6.10.1, CVE-2026-48156 fixed 6.12.0, plus ten more GHSA advisories in Sep-Oct 2026); fixes are fast but untrusted files should be processed with timeouts. pdfcpu: CVE-2026-38970 (uncontrolled recursion, through v0.11.1) and a wave of GHSA fixes in v0.16.0-v0.16.3 (integer overflows, panics, encrypted-string leak GHSA-ppm7-rg95-2c2p affecting v0.8.0-v0.16.1 where some strings stayed unencrypted, local image path confinement). qpdf/pikepdf: no new CVEs found for 2025-2026; pikepdf added decompression-bomb limits (MAX_IMAGE_PIXELS), qpdf limit controls (parser depth, decode memory) and fixed an out-of-bounds read and exponential-time comparison in 10.17. Recommendation: run parsing in a worker process with time/memory limits. |
| **limitations** | No rendering, no OCR, no signature creation, no text editing, no compare, no built-in redaction. pypdf is slow on large files and less robust on badly damaged PDFs. pikepdf/qpdf preserve structure but some operations (linearize, object stream rewrite) invalidate existing digital signatures unless saved incrementally - PYDEF must detect signed documents and warn. pdfcpu API churn (v0.16 breaking changes) and recent security issues; output of pdfcpu encrypt from v0.8.0-v0.16.1 should be regenerated. MPL-2.0 requires publishing any modified pikepdf files. Free-threaded Python support is new. |
| **build_vs_buy_score** | Build (assemble) - effort low: page operations, optimization, encryption and repair are covered almost entirely by pikepdf; only UI and orchestration need to be built. Commercial SDKs bring no real advantage for this feature set. |
| **pydef_role** | USE - core page-manipulation engine. Recommended: pikepdf (with bundled qpdf) as the primary in-process engine for merge/split/rotate/reorder/insert/delete, optimization (object streams, recompression, linearization, image downsampling helpers), AES-256 encryption/decryption and permissions, repair (open-and-resave with qpdf reconstruction, check_pdf_syntax), metadata/XMP and attachments, and as the content-stream layer for true redaction and text-edit experiments. pypdf: OPTIONAL - pure-Python fallback and convenience for AcroForm filling with appearance generation and simple annotations; pin to the latest 6.x and use strict mode/timeouts on untrusted input. pdfcpu: OPTIONAL sidecar CLI for features not convenient in pikepdf (n-up, booklet, poster, stamps/watermarks, form JSON export/import, signature evidence report, structural validation); pin >= v0.16.3. qpdf CLI optional for batch jobs and as a debugging tool. All licenses are permissive and compatible with a sold product; ship LICENSE/NOTICE files (Apache-2.0, MPL-2.0, BSD-3, IJG, OpenSSL) in the installer and do not modify pikepdf sources (or publish modified files). Pair with PDFium (pypdfium2) for rendering and pyHanko/DSS for signing. |

### Campos incertos (omitidos)

- capabilities
- latest_version
- packaging_footprint
- redaction_type

---

## 6 Editing existing PDF text (research track: PDFium FPDFText/edit API, content-stream rewriting with pikepdf/PDFBox, redact-and-redraw, subset fonts)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Editing existing PDF text (research track: PDFium FPDFText/edit API, content-stream rewriting with pikepdf/PDFBox, redact-and-redraw, subset fonts) |
| **category** | Editing technique (text_edit) - cross-library research line, not a single product |
| **maintainer** | Building blocks: PDFium (Google, BSD-3-Clause/Apache-2.0) via pypdfium2 (pypdfium2-team, Apache-2.0/BSD-3); pikepdf/qpdf (James R. Barlow / qpdf team); Apache PDFBox (Apache Software Foundation); fontTools (fonttools org, MIT). Reference implementations: Stirling-PDF v2 text editor (Stirling PDF Inc., MIT core), PDF4QT Editor (Jakub Melka, MIT), EmbedPDF (EmbedPDF/CloudPDF, Apache-2.0, PDFium fork), LibreOffice Draw PDF import (The Document Foundation, MPL-2.0 with Poppler GPL helper). |
| **latest_version** | Reference points as of 2026-10: Stirling-PDF 2.x text editor (introduced as alpha in 2.0, December 2025; editor code still changing in October 2026, e.g. PdfTextEditorCharcodeController and cross-font charcode tests); PDFium main branch exposes FPDFText_SetText, FPDFText_SetCharcodes, FPDFText_LoadFont, FPDFText_LoadCidType2Font, FPDFPage_RemoveObject and FPDFPage_GenerateContent; PDFBox 3.0.8 (2026-07-11); pikepdf 10.17.0 (2026-10-11); PDF4QT 1.6.0.0 (2026-06-14). |
| **activity** | Very active area in 2025-2026: Stirling-PDF (about 95k GitHub stars, daily commits) is iterating on a PDF-to-JSON-to-PDF editor backed by PDFBox and a PDFium-WASM frontend; PDF4QT added page-content editing in 1.4 (2024) and keeps fixing it (undo/redo in 1.6); EmbedPDF focuses on annotation and true redaction but does not advertise editing existing text. Commercial tools (Acrobat, Foxit, Apryse) remain clearly ahead; no permissive open-source project offers Acrobat-grade paragraph reflow yet. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | Technique (no single license). Permissive building blocks: PDFium BSD-3-Clause AND Apache-2.0; pypdfium2 Apache-2.0 OR BSD-3-Clause; pikepdf MPL-2.0; qpdf Apache-2.0; PDFBox Apache-2.0; fontTools MIT; Stirling-PDF core MIT (proprietary dirs excluded); PDF4QT MIT; EmbedPDF Apache-2.0. |
| **license_scope** | Code licenses only. Separate concern: font licenses - re-embedding or extending a document's embedded font, or substituting a system font, is governed by the font's embedding permissions (OS/2 fsType) and EULA; safest substitutes are OFL/Apache metric-compatible fonts (Liberation, Carlito, Caladea, Noto, DejaVu-style families). Stirling-PDF: text editor backend lives in app/core (MIT) and frontend in frontend/src/editor/core (MIT); directories app/proprietary, frontend/src/editor/proprietary, desktop, saas, cloud and engine are under separate non-MIT licenses - only reuse code from MIT paths. |
| **license_obligations** | Attribution and license texts (BSD-3, Apache-2.0 NOTICE, MIT). MPL-2.0 (pikepdf) only if its files are modified. If copying Stirling-PDF or PDF4QT code: keep MIT copyright notices. Font embedding: respect fsType restrictions (no embedding of 'restricted license' fonts) and OFL terms (keep font names/licence if bundled). |
| **transitive_license_risk** | High if the wrong path is picked: PyMuPDF/MuPDF (AGPL) has the most convenient Python text-replacement API and must be avoided; LibreOffice Draw PDF import relies on Poppler (GPL) in a separate xpdfimport process; Word-sys's PDF Editor and similar Linux editors are GPL; Open PDF Studio is LGPL. Ghostscript (AGPL) must not be used for re-distilling edited pages. The PDFium/pikepdf/PDFBox/fontTools path is fully permissive. |
| **can_be_sold** | Yes - if implemented with the permissive stack (PDFium/pypdfium2 + pikepdf + fontTools, optionally PDFBox sidecar); Stirling-PDF and PDF4QT MIT code can be used as reference or copied with attribution. |
| **cost** | Free (open-source building blocks); main cost is engineering effort (several person-months for a robust editor). |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | render: PDFium (pypdfium2) for display and text geometry. annotate: N/A. page_ops: N/A. text_edit: the subject - five permissive techniques: (1) Overlay/white-out plus new FreeText or text object (trivial, but original text stays in the file - unacceptable alone); (2) In-stream replacement: parse page content with pikepdf.parse_content_stream or PDFBox PDFStreamParser, locate the Tj/TJ/'/" operator that produced the run (match text-extraction positions from PDFium FPDFText_GetCharBox or PDFBox TextPosition), re-encode the new string with the font's own encoding (PDFBox PDFont.encode or a reverse ToUnicode/cmap map) and write back, adjusting TJ kerning/Tw/Tc to keep width; (3) PDFium object-level edit: enumerate FPDFPage_GetObject text objects, change text with FPDFText_SetText or FPDFText_SetCharcodes, then FPDFPage_GenerateContent regenerates the page content stream; (4) Redact-and-redraw: truly remove the glyphs of the old run (PDFium FPDFPage_RemoveObject or content-stream token removal) and draw a new text object with a matched font (original embedded font if it covers the glyphs, else a metric-compatible substitute loaded with FPDFText_LoadFont/LoadCidType2Font or PDFBox PDType0Font.load with subsetting), with application-side line breaking inside the detected paragraph box; (5) Whole-page regeneration from an intermediate model (Stirling-PDF PDF-to-JSON-to-PDF; PDF4QT page-content editor converting page content into editable elements and writing a new content stream). forms/signatures/ocr/conversion/compare: N/A (editing invalidates existing signatures - must warn). redaction: technique (4) reuses the true-redaction pipeline. |
| **text_edit_depth** | Achievable with permissive libraries: substitution in the content stream (same font, glyphs present) and redact-and-redraw with box-level reflow; true multi-column/paragraph reflow like Acrobat is not available off the shelf. Subset-font handling is the hardest part: embedded subsets (ABCDEF+Name) contain only the glyphs used in the original; Identity-H CID fonts map CIDs not Unicode; ToUnicode CMaps can be missing or wrong; Type3 fonts are glyph procedures. Findings: Stirling-PDF source notes that PDFium's reverse Unicode-to-CID lookup is broken for embedded subset fonts, so its frontend uses FPDFText_SetCharcodes with charcodes computed server-side by PDFBox PDFont.encode, reports characters the subset cannot encode and falls back to Helvetica per character; it also identifies fonts by SHA-256 of the embedded font program because PDFium strips subset tags and sibling subsets have different charcode spaces. PDFium's CPDF_FontSubsetter only creates new font objects for new text and does not extend existing subsets (no Type 1 support). Stirling's JSON pipeline copies embedded TrueType/OpenType/CID font programs, converts Type3 fonts via a signature-matched library font where possible, uses Liberation fonts for family matching (weight matching unfinished) and a fallback-font service for missing glyphs, and its backlog proposes blocking edits when no faithful font can be produced. LibreOffice developers state their import does not handle subset fonts well and needs the full fonts installed. Practical rule: check glyph coverage with fontTools (cmap/CharStrings of the extracted FontFile/FontFile2/FontFile3) before choosing in-place vs. substitute font. |
| **redaction_type** | Relevant dependency: an edit must remove the original glyphs (not just cover them), drop stale ToUnicode-visible text, and clean hidden/duplicate text layers (e.g. OCR invisible text, render mode 3) so search/copy shows only the new text. |
| **compare_capability** | Not applicable; recommended to pair edits with a visual diff (render before/after with PDFium) as a QA step. |
| **ai_capabilities** | None inherent. Optional: an LLM or heuristic layer could group runs into paragraphs or suggest font matches, but layout analysis (line/paragraph grouping) is typically rule-based (PDFium text page, PDFBox PDFTextStripper positions). |
| **pt_eid_integration** | Not applicable (signatures become invalid after editing; re-sign afterwards). |
| **language_support_pt** | Portuguese diacritics (a with tilde, c cedilla, accented vowels) are a typical failure case for subset fonts: a document whose subset never used a given accented glyph cannot encode it in place - the editor must fall back to a substitute font or redraw. Use full-coverage Latin fonts (Liberation/Noto) as fallbacks. |
| **language** | Python (pypdfium2 raw ctypes API, pikepdf, fontTools) - fully in-process; optional Java (PDFBox) sidecar for font encoding; JS/WASM (PDFium WASM, as in Stirling and EmbedPDF) for an in-browser editor; C++ reference (PDF4QT). |
| **windows_support** | All building blocks have Windows x64 (and mostly arm64) binaries: pypdfium2 wheels, pikepdf wheels, fontTools pure Python, PDFBox on any JRE. |
| **api_maturity** | Low-to-medium for this use case: PDFium edit APIs are partly marked 'Experimental', FPDFPage_GenerateContent rewrites the whole page content stream; PDFium text-page caches must be reloaded after edits. PDFBox offers solid content-stream parsing/writing and font encoding but no high-level 'replace text' API (official FAQ discourages it). pikepdf provides a clean content-stream token API without font logic. Stirling-PDF editor is still alpha. |
| **process_model** | Recommended: in-process Python (pypdfium2 + pikepdf + fontTools) in a worker process per document (PDFium is not thread-safe; serialize calls per process). Optional PDFBox sidecar (CLI/HTTP) for PDFont.encode-style charcode computation and Type3 handling, as done by Stirling-PDF. |
| **model_footprint** | Not applicable (no models). |
| **inference_runtime** | Not applicable. |
| **offline_privacy** | 100% local with the recommended stack; no telemetry. |
| **accuracy_benchmark** | No public benchmark for text-edit fidelity. Quality must be measured internally (render-diff of edited vs. original pages, glyph coverage success rate, copy/search correctness). |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | Risk comes from the parsers used: keep pypdfium2/PDFium, pikepdf and PDFBox up to date (PDFBox 3.0.8 fixed CVE-2026-33929/CVE-2026-23907 in example code only); process untrusted PDFs in a sandboxed worker with limits; ensure removed text really disappears (otherwise edits leak original content). |
| **limitations** | No permissive library offers Acrobat-style paragraph reflow; subset fonts frequently lack needed glyphs (especially accented characters); fonts without ToUnicode or with Type3 glyphs are hard; justified text and TJ kerning arrays make width preservation difficult; FPDFPage_GenerateContent may alter or bloat content streams and drop marked-content/tag structure; editing scanned PDFs requires OCR first; edits invalidate signatures and may break PDF/A; font licensing restricts embedding of substitutes; Stirling-PDF notes bold/italic weight matching is unfinished. |
| **pydef_role** | INVESTIGATE / BUILD IN PHASES - biggest gap vs. Acrobat. Recommended practical approach: Phase 1 (MVP, 'Edit text box'): use PDFium (pypdfium2) text page to group characters into lines/paragraphs and show an editable box in the web UI; on commit perform redact-and-redraw - truly remove the original glyphs (PDFium FPDFPage_RemoveObject or pikepdf content-stream token removal, the same code path as the true-redaction feature), then draw the new text with the original embedded font if fontTools confirms all glyphs exist in the subset (encode via the font's cmap/ToUnicode reverse map and FPDFText_SetCharcodes or a pikepdf-written Tj), otherwise with a metric-compatible OFL/Apache substitute (Liberation Sans/Serif/Mono, Carlito, Caladea, Noto) embedded as a new subset; do line breaking inside the original box in Python. Phase 2 ('quick fix'): in-place charcode replacement for small same-font edits to preserve exact appearance, adjusting TJ spacing; flag any character that falls back to a substitute font in the UI (as Stirling does). Phase 3: Type3 and CID edge cases, bold/italic matching, multi-line reflow across a detected column, optional PDFBox sidecar for PDFont.encode where PDFium/fontTools fall short. Always: save as new revision, warn when signatures/PDF-A will be invalidated, run a render-diff QA check, and never use PyMuPDF/MuPDF, Ghostscript or Poppler-based paths (AGPL/GPL). Use Stirling-PDF's MIT-licensed PdfTextEditorCharcodeController/PdfJsonConversionService and PDF4QT's editor as references; avoid LibreOffice Draw import (lossy, Poppler GPL). |

### Campos incertos (omitidos)

- build_vs_buy_score
- business_model_reference
- license_change_history
- packaging_footprint
- standards_compliance

---

## 7 PDF4QT (Pdf4QtEditor, Pdf4QtViewer, Pdf4QtDiff, Pdf4QtPageMaster, PdfTool CLI)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | PDF4QT (Pdf4QtEditor, Pdf4QtViewer, Pdf4QtDiff, Pdf4QtPageMaster, PdfTool CLI) |
| **category** | Reference / component - full open-source PDF editor and library (viewer, editor, compare, signatures, OCR, page organizer) |
| **maintainer** | Jakub Melka (author and main maintainer, free-time project) and contributors; GitHub JakubMelka/PDF4QT. |
| **latest_version** | v1.6.0.0 released 2026-06-14 (image compression in PageMaster, PageMaster UX refresh, editor/viewer improvements, scan-and-edit plugin foundation). Previous: v1.5.3.1 (2026-01-22), v1.5.2.0 (2025-09-20), v1.5.1.0 (2025-04-27), v1.5.0.0 (2025-03-09). OCR (Tesseract, issue #85) merged on master in Sep-Oct 2026, not yet in a tagged release. |
| **activity** | Active: commits almost daily in October 2026 (OCR, checkbox and Blend2D fixes), 4 releases since 2025, about 1.5k GitHub stars, 151 forks, ~25 open issues. Bus-factor risk is high (essentially one maintainer working in his free time); repository includes AGENTS.md/CLAUDE.md suggesting AI-assisted development. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | MIT (relicensed from LGPL-3.0 on 2025-04-27). |
| **license_scope** | Application and library code under MIT. Third-party runtime dependencies keep their own licenses: Qt 6 (LGPL-3.0 for the modules used: Core, Gui, Widgets, Svg, Xml, PrintSupport, TextToSpeech, Concurrent, Network), OpenSSL 3 (Apache-2.0), FreeType (FTL or GPL-2.0 dual - FTL chosen), libjpeg (IJG), OpenJPEG (BSD-2-Clause), LittleCMS (MIT), Blend2D (Zlib), zlib, libpng, Clipper2 (BSL-1.0), oneTBB (Apache-2.0), Tesseract (Apache-2.0) and Leptonica (BSD-2), tessdata models (Apache-2.0). |
| **license_obligations** | MIT: keep copyright and permission notice. Qt LGPL-3.0: dynamic linking to Qt, allow users to replace Qt libraries, provide Qt source or written offer, include LGPL text, no anti-reverse-engineering clauses for Qt parts (or buy a Qt commercial license). FreeType FTL: credit in documentation. IJG libjpeg: attribution statement. Apache-2.0 components: LICENSE/NOTICE. |
| **transitive_license_risk** | No AGPL/GPL hard dependency found: all used Qt modules are LGPL (no GPL-only modules such as Qt Charts). Main obligation is LGPL-3 for Qt; FreeType must be used under FTL (not GPL-2). Older releases before 2025-04-27 are LGPL-3.0 - use code from MIT-era commits only. |
| **license_change_history** | LGPL-3.0 to MIT on 2025-04-27 (by the original author, to allow commercial use and avoid CLA). No CLA required now; contributions must be MIT. Risk of a reversal is low but a single-maintainer project could stall. |
| **can_be_sold** | Yes - with conditions (MIT attribution; Qt LGPL-3 obligations if Qt is shipped). |
| **cost** | Free. |
| **business_model_reference** | N/A (non-commercial, free-time open source; no paid edition). |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **ai_capabilities** | None (no LLM features). Text-to-speech and audio book export use OS speech engines via Qt TextToSpeech. |
| **language** | C++20 with Qt 6 (recommended 6.9+); CMake/vcpkg build. No official Python bindings - integration via the PdfTool CLI or a custom C API/pybind11 wrapper. |
| **api_maturity** | Library (Pdf4QtLibCore/Pdf4QtLibWidgets) is substantial and well-structured but not marketed as a stable public SDK; API docs are limited to source comments; unit tests exist. CLI (PdfTool) is the most stable integration surface. |
| **process_model** | Sidecar is the realistic model for PYDEF: call PdfTool / Pdf4QtDiff as external processes, or host a small custom C++ service linking Pdf4QtLibCore (Qt event loop, multithreaded internally). In-process Python embedding would require writing bindings and shipping Qt DLLs. |
| **packaging_footprint** | Windows package about 30 MB (MSI/MSIX/ZIP) including Qt 6 DLLs, OpenSSL and other libs; Tesseract OCR adds tessdata models (por/eng fast ~2-15 MB each). Coexists with a Python/PyInstaller app as a separate folder; Qt DLLs must remain replaceable (LGPL). |
| **model_footprint** | OCR: Tesseract LSTM models (tessdata_fast ~2-4 MB per language, tessdata_best ~10-15 MB), CPU-only, low RAM; no GPU required. |
| **inference_runtime** | Tesseract (native C++ LSTM engine); no ONNX/PyTorch. |
| **offline_privacy** | 100% local desktop application; no telemetry found. |
| **accuracy_benchmark** | No published benchmarks for PDF4QT itself; OCR accuracy equals Tesseract (known to be behind modern VLM/transformer OCR on OmniDocBench-style benchmarks). |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **build_vs_buy_score** | Use as reference (free) - reusing algorithms (diff, redaction, signing incremental update, page organizer UX) saves design time; integrating as a bundled sidecar is moderate effort; porting C++ code to Python is high effort. |
| **pydef_role** | REFERENCE (optional sidecar). Best use: (1) design and algorithm reference with a permissive MIT license - study Pdf4QtDiff (text+visual compare), PDFRedact (true redaction by recompiling page content), PDFDocumentSigner (incremental signing with retry on reservation size), PageMaster UX and the optimizer; code can be legally reused with attribution. (2) Optional sidecar: ship PdfTool/Pdf4QtDiff as an external helper for compare or redaction if PYDEF's own Python implementation is not ready, accepting Qt LGPL-3 obligations (~30 MB). (3) Competitive benchmark for features an office expects. Do not make it the core engine: PYDEF should keep PDFium (render/text), pikepdf (structure) and a dedicated signing stack (pyHanko/DSS), because PDF4QT is single-maintainer, C++/Qt-only and lacks Python bindings. |

### Campos incertos (omitidos)

- capabilities
- compare_capability
- language_support_pt
- limitations
- pt_eid_integration
- redaction_type
- security_posture
- standards_compliance
- text_edit_depth
- windows_support

---

## 8 Apache PDFBox 3.x (pdfbox, fontbox, xmpbox, preflight, pdfbox-tools) - used as a Java sidecar

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Apache PDFBox 3.x (pdfbox, fontbox, xmpbox, preflight, pdfbox-tools) - used as a Java sidecar |
| **category** | Engine (low-level PDF creation/editing, text extraction, rendering, AcroForm, digital-signature plumbing, PDF/A-1b preflight) |
| **maintainer** | Apache Software Foundation - Apache PDFBox PMC (long-standing committers such as Tilman Hausherr, Andreas Lehmkuehler, Maruan Sahyoun). |
| **activity** | Steady, mature ASF project: 2-3 maintenance releases per year on 3.0.x plus parallel 2.0.x security/bug releases, active JIRA and mailing lists. Very low abandonment risk (ASF governance, used by Stirling-PDF, Apache Tika, EU DSS, many enterprises). |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | Apache-2.0 |
| **license_scope** | Code only. Optional dependencies: Bouncy Castle (MIT) for public-key encryption and signing examples; commons-logging (Apache-2.0); JBIG2 ImageIO plugin (Apache-2.0); jai-imageio-jpeg2000 (BSD-3 with a nuclear-facility disclaimer) for JPEG 2000 decoding; Java runtime (e.g. Eclipse Temurin/OpenJDK GPL-2.0 with Classpath Exception - redistributable in a commercial installer). |
| **license_obligations** | Ship LICENSE and NOTICE files (PDFBox NOTICE includes third-party attributions such as Adobe AFM/glyph-list and ICC profile notices), state modifications if PDFBox is patched. Bouncy Castle MIT notice. OpenJDK GPL+CE: no copyleft on the application, include its license/notice files when bundling a JRE. No user or revenue limits. |
| **transitive_license_risk** | Low. Core PDFBox has no GPL/AGPL deps. Caveats: EU DSS (common PAdES stack built on PDFBox) is LGPL-2.1 - acceptable via separate jars but adds obligations; avoid iText (AGPL) and Ghostscript (AGPL) companions; jai-imageio-jpeg2000 carries a non-standard BSD clause (review before bundling; alternative is OpenJPEG-based decoding elsewhere). |
| **license_change_history** | Always Apache-2.0 (ASF project); no change risk. |
| **can_be_sold** | Yes |
| **cost** | Free (open source). |
| **business_model_reference** | N/A (ASF community project). |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | render: yes - PDFRenderer (Java2D) to images/printing; slower and slightly less faithful than PDFium on complex files. annotate: yes - full PDAnnotation model (create/modify/flatten, appearance stream construction for several types). page_ops: yes - PDFMergerUtility (merge with AcroForm/outline handling), Splitter, import/remove/rotate pages, page boxes, outlines, page labels, overlay/watermark (Overlay class). text_edit: low-level only - PDFStreamParser and ContentStreamWriter for token-level content-stream rewriting, PDFont.encode to compute charcodes, PDType0Font.load with subsetting for new text; no high-level replace-text API. forms: yes - AcroForm filling, field creation, appearance generation, flattening, FDF/XFDF import/export; XFA only as raw data (no rendering). signatures: yes (plumbing) - PDSignature, external signing interface, incremental saves (saveIncremental/saveIncrementalForExternalSigning), DocMDP/FieldMDP, examples for CMS signing with Bouncy Castle, timestamping (TSA), visible signatures, LTV (AddValidationInformation creates DSS/VRI); validation and full PAdES profiles left to the application or EU DSS. ocr: none (pair with Tesseract). conversion: text extraction (PDFTextStripper, by-area), image extraction, image-to-PDF, PDF debugger; no Office conversion. compare: none. redaction: none built-in (implementable by removing content-stream operators/images; must also clean annotations, metadata, hidden text). encryption: RC4/AES-128/AES-256 password and public-key (certificate) security, permissions. Also: XMP (xmpbox), embedded files, optional content, fonts (fontbox TrueType/CFF/Type1 parsing). |
| **text_edit_depth** | Content-stream substitution possible at token level (Tj/TJ operands) when the existing font's encoding contains the needed glyphs (PDFont.encode throws or reports missing glyphs otherwise); new text can be added with a newly embedded subset font. No reflow. Stirling-PDF uses PDFBox server-side to encode Unicode to charcodes for its PDFium-WASM editor and to build a PDF-to-JSON-to-PDF editing pipeline, which demonstrates the practical approach and its subset-font limits. |
| **redaction_type** | No native redaction; true removal must be coded (delete/replace text-showing operators and image XObjects within regions, flatten/remove annotations, strip XMP/Info, embedded files, JavaScript). Overlay-only redaction is easy but insecure. |
| **compare_capability** | None. |
| **ai_capabilities** | None. |
| **standards_compliance** | PDF 1.x and partial PDF 2.0 (ISO 32000-2) read/write. Preflight module validates PDF/A-1b only (no PDF/A-2/3/4 or PDF/UA - use veraPDF, which is GPL/MPL dual, for broader validation). Can generate PDF/A-conformant files if the application embeds fonts, OutputIntent and XMP correctly (examples provided). PAdES: provides the low-level building blocks (signature dictionary, ByteRange, incremental update, DSS for LTV, document timestamps) to create B-B through B-LTA, but conformance depends on the CMS/CAdES code (Bouncy Castle or EU DSS); no built-in eIDAS validation. |
| **pt_eid_integration** | None built-in. Possible via Java: PKCS#11 (SunPKCS11 with the Portuguese Cartao de Cidadao middleware pteidlib/Autenticacao.gov) or Windows-MY keystore for the CC certificate; CMD/SCMD and CSC remote signing via external-signing interface (hash sent to remote service) - integration code must be written; TSA via RFC 3161 example code; EU trusted lists via EU DSS (LGPL). |
| **language_support_pt** | Not applicable to linguistic quality; Unicode text extraction handles Portuguese diacritics when ToUnicode maps are correct. |
| **language** | Java (Java 8+ for 3.0.x); usable from Python via a sidecar (CLI pdfbox-app.jar, small HTTP/JSON-RPC service) or JPype/Py4J; .NET ports exist but are third-party. |
| **windows_support** | Runs on any Windows x64/arm64 JRE (Java 8+; recommend Java 17/21 LTS). |
| **api_maturity** | Very mature, stable 3.0 API (breaking changes vs 2.0 documented in a migration guide, e.g. Loader.loadPDF, RandomAccessRead); extensive examples module, FAQ and mailing list; Javadoc complete. Some areas (signing, PDF/A, redaction) rely on example code rather than finished APIs. |
| **model_footprint** | Not applicable. |
| **inference_runtime** | Not applicable. |
| **offline_privacy** | 100% local; no telemetry. |
| **accuracy_benchmark** | Not applicable; PDFBox is commonly used as a text-extraction baseline in document-AI benchmarks (lower layout accuracy than ML-based parsers). |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | CVE-2026-23907 (CVSS 5.3, path traversal CWE-22 in the ExtractEmbeddedFiles example, affecting 2.0.24-2.0.35 and 3.0.0-3.0.6 per NVD; fixed in 3.0.7) and its incomplete-fix follow-up CVE-2026-33929 (prefix-matching path check; fixed in 3.0.8/2.0.37). Both are in example code, relevant only if copied into production. Historic DoS/OOM issues on malformed PDFs (e.g. 2021 CVEs) have been fixed; Java memory safety reduces RCE risk. Use 3.0.8+, set memory limits (MemoryUsageSetting / -Xmx) and timeouts for untrusted files. |
| **limitations** | Requires a JRE (installer size, startup latency ~0.5-1 s per CLI call unless a resident service is used); rendering slower than PDFium; no OCR, compare, Office conversion or built-in redaction; Preflight limited to PDF/A-1b; signing/PAdES/LTV require custom code or EU DSS; no high-level text replace; XFA not rendered; 4.0 will bring API changes. |
| **build_vs_buy_score** | Use (free) for forms, low-level edits and signing plumbing - moderate integration effort (sidecar protocol, JRE packaging); building PAdES signing on top of PDFBox + Bouncy Castle is moderate effort, cheaper than commercial SDKs. |
| **pydef_role** | OPTIONAL (strong candidate sidecar). Use a bundled jlink JRE + PDFBox 3.0.8 service for tasks where the Python stack is weak: AcroForm creation/filling with reliable appearance generation and flattening, font encoding for text editing (PDFont.encode / subset embedding, as Stirling-PDF does), PDF/A-1b preflight, incremental-save signing pipeline (with Bouncy Castle or EU DSS for PAdES B-B..B-LTA, CC via PKCS#11, CMD/CSC via external signing) and DSS/LTV augmentation. Keep PDFium for rendering and pikepdf for page operations; if the team prefers a pure-Python product, pyHanko (MIT) can cover signing and PDFBox can be dropped. Do not copy the ExtractEmbeddedFiles example; pin >= 3.0.8 and run the sidecar on localhost with job isolation and memory limits. |

### Campos incertos (omitidos)

- latest_version
- packaging_footprint
- process_model

---

## 9 OCRmyPDF 17 + Tesseract 5.5 + veraPDF (OCR to PDF/A chain without Ghostscript)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | OCRmyPDF 17 + Tesseract 5.5 + veraPDF (OCR to PDF/A chain without Ghostscript) |
| **category** | OCR / PDF-A conversion pipeline (OCR engine + PDF/A producer + independent PDF/A/UA validator) |
| **maintainer** | OCRmyPDF: James R. Barlow and community (github.com/ocrmypdf/OCRmyPDF); pikepdf (PDF/A prepare/validate backend): James R. Barlow; Tesseract: tesseract-ocr community (Stefan Weil, Zdenko Podobny et al.; Windows builds by UB Mannheim); veraPDF: veraPDF Consortium / Open Preservation Foundation + PDF Association + Dual Lab |
| **latest_version** | OCRmyPDF v17.13.0 (GitHub release 2026-09-28; docs already list v17.13.1 with pikepdf[pdfa]>=10.17); pikepdf 10.17.0 (2026-10-11); Tesseract 5.5.3 (2026-07-24; previous 5.5.2 2025-12-26, 5.5.1 2025-05-25); veraPDF 1.30.3 (2026-10-09) |
| **activity** | Very active. OCRmyPDF shipped ~25 point releases in the 17.x series during 2026 (17.0 through 17.13), commits daily (dependabot merges on 2026-10-23), ~35k GitHub stars, ~67 open issues; essentially a single lead maintainer (bus-factor risk) but long track record since 2013. pikepdf releases every 1-3 weeks in late 2026 with a large new PDF/A module. Tesseract: slow but steady patch releases (5.5.x), commits on 2026-10-24; LSTM engine is mature, no new major engine development. veraPDF: funded consortium, 1.30.x releases in 2026, low abandonment risk. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | OCRmyPDF: MPL-2.0; pikepdf: MPL-2.0; Tesseract: Apache-2.0; veraPDF: GPL-3.0-or-later OR MPL-2.0 (dual, recipient chooses); Ghostscript (now optional, to avoid): AGPL-3.0 or Artifex commercial |
| **license_scope** | Code: OCRmyPDF/pikepdf MPL-2.0 (file-level weak copyleft), qpdf (inside pikepdf) Apache-2.0, Tesseract Apache-2.0, veraPDF dual GPLv3/MPLv2 (choose MPL-2.0). Models: Tesseract traineddata (tessdata, tessdata_fast, tessdata_best incl. 'por') are published under Apache-2.0. Runtime/CLI: no separate EULA or telemetry terms; veraPDF needs a Java runtime (choose an OpenJDK build such as Eclipse Temurin, GPLv2+Classpath Exception). Optional OCRmyPDF helpers have their own licenses: unpaper GPL-2.0, pngquant GPL-3.0 (commercial license available), jbig2enc Apache-2.0, Ghostscript AGPL-3.0. |
| **license_obligations** | MPL-2.0 (OCRmyPDF, pikepdf, veraPDF-as-MPL): ship notices, make source of the MPL-covered files (and any modifications to those files) available; your own proprietary code can remain closed. Apache-2.0 (Tesseract, qpdf, pypdfium2/PDFium, uharfbuzz): include LICENSE and NOTICE files, state changes. LGPL-3.0 Python deps of OCRmyPDF (fpdf2 LGPL-3.0-only, img2pdf LGPL-3.0): ship as separate replaceable modules (normal pip/site-packages layout or unpacked folder, not frozen into a single obfuscated binary), provide license text and allow relinking/replacement; avoid static freezing into a onefile PyInstaller exe without a way to replace them. No user or revenue limits on any component. |
| **license_change_history** | No license changes: OCRmyPDF moved from GPLv3 to MPL-2.0 in 2019 (v9) and has stayed MPL-2.0; Tesseract Apache-2.0 since 2006; veraPDF dual GPLv3/MPLv2 since inception. Low risk of future relicensing (community/consortium projects, many contributors). Ghostscript remains AGPL. |
| **can_be_sold** | Yes, with conditions: MPL-2.0/Apache-2.0 notices and source of MPL files, LGPL fpdf2/img2pdf kept replaceable, and Ghostscript/unpaper/pngquant not bundled (use --pdfa-backend internal, --rasterizer pypdfium). |
| **cost** | Free (all open source). Optional paid: Artifex Ghostscript commercial license if Ghostscript fallback is ever needed; pngquant commercial license; veraPDF commercial support via its members. |
| **business_model_reference** | Not a competitor. Community open source; OCRmyPDF maintainer accepts sponsorship and offers paid consulting; veraPDF is consortium-funded (originally EU PREFORMA project) with commercial support from members (Dual Lab, PDF Association). Acrobat's equivalent (Scan & OCR + Preflight PDF/A) is bundled in Acrobat Pro subscription. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **text_edit_depth** | None. OCRmyPDF only overlays an invisible text layer (render mode 3) over the original image; it does not edit content streams for user editing. Fonts: uses its own glyphless/Noto fonts for the OCR layer (17.9 can use any installed Noto font for missing glyphs). |
| **redaction_type** | Not applicable (no redaction). Note: OCRmyPDF discards embedded thumbnails and Adobe search indexes (17.6) and can strip/replace metadata during PDF/A conversion, but this is not a redaction feature. |
| **compare_capability** | None. |
| **ai_capabilities** | None built in. Produces searchable text (and sidecar .txt) that can feed PYDEF's AI layer (summaries, Q&A, NER). Tesseract is classical LSTM OCR, not an LLM. |
| **standards_compliance** | PDF/A generation: PDF/A-1b, 2b, 3b (OCRmyPDF output types pdfa-1/2/3). Since 17.13 the Ghostscript-free 'speculative' path uses pikepdf.pdfa prepare + validator (repairs output intents to sRGB, adds CIDSet for PDF/A-1, handles PDF/A-3 attachments, named destinations, annotation flags); files not approved fall back to Ghostscript under 'auto' or fail with exit code 10 under '--pdfa-backend internal'. Validation: veraPDF is the industry-reference open validator (PDF/A-1..4 all levels, PDF/UA-1 and PDF/UA-2, WCAG 2.2 machine-checkable subset) - use it as independent QA/validation, not generation. No PAdES, no PDF/UA generation (only basic tagging mode). |
| **pt_eid_integration** | None (out of scope). Note that PDF/A conversion must happen before any PAdES signing with Cartao de Cidadao/CMD, otherwise signatures are broken. |
| **language** | OCRmyPDF and pikepdf: Python (>=3.11, 3.12+ recommended) with C++ (qpdf via pybind11) in pikepdf; Tesseract: C++ (CLI and C API; Python via subprocess or tesserocr Cython binding); veraPDF: Java (CLI, REST server, Java library). |
| **api_maturity** | High. OCRmyPDF has a stable CLI and Python API (ocrmypdf.ocr()), documented on readthedocs, with pluggy plugin hooks; 17.0 introduced breaking change (hooks receive OcrOptions/pydantic model instead of argparse.Namespace; lossy JBIG2 removed). 17.11 allows concurrent in-process jobs (readers-writer lock on plugin state). pikepdf.pdfa API is new (2026) and evolving quickly. Tesseract CLI/API very stable. veraPDF CLI and REST API are mature and widely used in archives. |
| **process_model** | OCRmyPDF runs in-process (Python API) but spawns Tesseract as a subprocess per page and uses a process pool for parallelism (multiprocessing on Windows uses spawn; call from a dedicated worker/sidecar process to avoid UI stalls and to isolate crashes). Recommended for PYDEF: run OCRmyPDF in a background Python worker process; Tesseract as bundled tesseract.exe sidecar; veraPDF as Java CLI sidecar or long-running REST server (startup JVM cost ~1-2 s). |
| **inference_runtime** | Tesseract native C++ LSTM engine (CPU, uses AVX2/AVX512/NEON SIMD; OpenMP optional). No ONNX/PyTorch. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | Removing Ghostscript eliminates the riskiest component (Ghostscript has a steady stream of RCE/sandbox-escape CVEs, e.g. CVE-2023-36664, CVE-2024-29510). OCRmyPDF 17.x shipped security hardening: 17.12 --sidecar refuses to overwrite input, 17.10 hardened watcher (no symlink following), 17.8 stdout protection, 17.4.2 avoided vulnerable Pillow pin. pikepdf/qpdf parse untrusted PDFs in-process (fuzzed by OSS-Fuzz) and pypdfium2 bundles Google PDFium (patched with Chrome). Tesseract only sees rasterized images (low risk). Run OCR in a sandboxed worker process with timeouts for malicious PDFs. |
| **limitations** | Tesseract quality is limited for handwriting, poor scans, multi-column/complex tables and stamps; no layout/structure (only text layer). Ghostscript-free PDF/A path rejects some inputs (exit code 10 with --pdfa-backend internal) - PYDEF needs a fallback UX (keep as normal PDF or offer optional user-installed Ghostscript at user's own license). pikepdf PDF/A validator is new and not as complete as veraPDF (some features reported as 'unsupported'). veraPDF requires Java (installer size) and validates only; it does not fix files. OCRmyPDF breaks existing digital signatures. Single maintainer for OCRmyPDF/pikepdf. Optional features --clean (unpaper) and lossy PNG (pngquant) are GPL and should be excluded. Windows arm64 Tesseract not first-class. |
| **build_vs_buy_score** | Strong 'use, do not build': 2-5 days to integrate the existing chain versus months to build OCR + PDF/A conformance; commercial alternatives (ABBYY FineReader Engine, Adobe PDF Services, Apryse OCR module) cost thousands per year. |
| **pydef_role** | USE as the default 'Scan & OCR / Save as PDF/A' engine. Recommended architecture: (1) PYDEF background worker calls ocrmypdf.ocr(..., output_type='pdfa-2', pdfa_backend='internal', rasterizer='pypdfium', language='por+eng', skip_text/redo_ocr per user choice) - Ghostscript is never called, keeping the product free of AGPL; (2) bundle Tesseract 5.5.x x64 (UB Mannheim build) with por/eng tessdata_fast by default and tessdata_best as optional download; (3) on exit code 10 (not approvable as PDF/A without Ghostscript) save a normal searchable PDF and tell the user; (4) offer veraPDF (MPL-2.0 option, with a trimmed JRE) as an optional 'Validate PDF/A / PDF/UA' add-on and as CI QA for PYDEF's own outputs; (5) keep OCR engine pluggable via OCRmyPDF plugin hooks so RapidOCR/PaddleOCR or VLM OCR can replace Tesseract for hard documents. Avoid: Ghostscript, unpaper, pngquant, ocrmypdf[heic]. Comply with MPL-2.0/Apache NOTICE files and LGPL replaceability for fpdf2/img2pdf. |

### Outras informações

**sources**:
- https://ocrmypdf.readthedocs.io/en/latest/releasenotes/version17.html
- https://ocrmypdf.readthedocs.io/en/latest/installation.html
- https://github.com/ocrmypdf/OCRmyPDF/releases
- https://pypi.org/project/ocrmypdf/
- https://github.com/pikepdf/pikepdf/releases
- https://pypi.org/project/pikepdf/
- https://github.com/tesseract-ocr/tesseract/releases
- https://github.com/UB-Mannheim/tesseract/wiki
- https://verapdf.org/home/
- https://github.com/veraPDF/veraPDF-library/releases
- https://pypi.org/project/fpdf2/
- https://pypi.org/project/img2pdf/
- https://pypi.org/project/pypdfium2/

### Campos incertos (omitidos)

- accuracy_benchmark
- capabilities.signatures
- language_support_pt
- model_footprint
- offline_privacy
- packaging_footprint
- transitive_license_risk
- windows_support

---

## 10 PaddleOCR 3 (PP-OCRv6) / RapidOCR / Windows native OCR (Windows.Media.Ocr and Windows AI TextRecognizer)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | PaddleOCR 3 (PP-OCRv6) / RapidOCR / Windows native OCR (Windows.Media.Ocr and Windows AI TextRecognizer) |
| **category** | Lightweight OCR engines (modern deep-learning OCR via ONNX Runtime; OS-native OCR without bundled dependencies) |
| **maintainer** | PaddleOCR / PaddleX / PaddlePaddle: Baidu (PaddlePaddle team); RapidOCR: RapidAI open-source community (lead SWHL) - repackages PaddleOCR models as ONNX/OpenVINO/MNN etc.; Windows.Media.Ocr and Microsoft.Windows.AI.Imaging.TextRecognizer: Microsoft (Python projections via pywinrt community, MIT) |
| **latest_version** | PaddleOCR 3.7.0 (2026-06-11, introduces PP-OCRv6 tiny/small/medium); PaddlePaddle framework 3.4.0 on GitHub (2026-09-11; PyPI paddlepaddle 3.3.1, 2026-03-26); RapidOCR 3.10.0 (2026-10-08, default PP-OCRv6 small + onnxruntime); onnxruntime 1.31.0 (2026-10-09); Windows.Media.Ocr: part of Windows 10/11 (pywinrt package winrt-Windows.Media.Ocr 10.0.28000.x, 2026-10-24); Windows App SDK text recognition docs updated 2026-10-01 (winui3-Microsoft.Windows.AI.Imaging 3.2.1 on PyPI, 2025-06-06) |
| **activity** | PaddleOCR: extremely popular (~91.6k GitHub stars), frequent 3.x releases in 2026 (3.4.1 Apr, 3.5 Apr, 3.6 May, 3.7 Jun), Baidu-funded; no tagged release since June but repo pushed Sept 2026. RapidOCR: ~8.3k stars, monthly releases (3.9.0 Jun, 3.9.1 Jul, 3.9.2 Jul, 3.10.0 Oct 2026), commits daily, small core team (bus factor on SWHL) but backed by sponsors; widely used as Docling's default OCR. Windows OCR: OS component maintained by Microsoft; legacy Windows.Media.Ocr is stable/frozen, new TextRecognizer (Windows AI APIs) actively developed for Copilot+ PCs. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | PaddleOCR: Apache-2.0; PaddleX: Apache-2.0; PaddlePaddle: Apache-2.0; RapidOCR: Apache-2.0; ONNX Runtime: MIT; OpenVINO: Apache-2.0; pywinrt projections (winrt-*, winui3-*): MIT; Windows OCR APIs: proprietary OS component (Windows license) |
| **license_scope** | Code: all Apache-2.0/MIT. Weights: official PaddlePaddle Hugging Face model cards for PP-OCRv5/PP-OCRv6 (including official ONNX exports PaddlePaddle/PP-OCRv6_*_onnx) are tagged Apache-2.0; RapidOCR added MODEL_LICENSES.md (v3.10, Oct 2026) confirming its converted PaddleOCR-derived ONNX artifacts are Apache-2.0 with Baidu copyright attribution and no non-commercial restriction. Runtime: ONNX Runtime MIT (DirectML EP uses DirectML redistributable under Microsoft license), OpenVINO Apache-2.0. Windows OCR: no redistribution - the app calls OS APIs covered by the end user's Windows license; language packs installed via Windows capabilities; TextRecognizer model delivered by Windows Update/Windows App SDK on Copilot+ PCs. |
| **license_obligations** | Apache-2.0: include LICENSE and NOTICE, keep Baidu/PaddleOCR copyright and RapidOCR attribution for bundled models (per MODEL_LICENSES.md), mark modifications. MIT (onnxruntime, pywinrt): include copyright notice; onnxruntime ships ThirdPartyNotices.txt that must be included. No user/revenue limits. Windows OCR: none beyond Windows SDK/App SDK terms (Windows App SDK is MIT for the open parts; experimental channel APIs cannot be shipped to the Store). |
| **license_change_history** | No changes: PaddleOCR Apache-2.0 since 2020, RapidOCR Apache-2.0 since 2021; RapidOCR clarified model licensing in Oct 2026 (issue #739). Low risk of relicensing (Baidu strategy is open models to drive PaddlePaddle adoption; forks remain Apache). |
| **can_be_sold** | Yes. PaddleOCR/RapidOCR code and PP-OCR weights are Apache-2.0 (attribution + NOTICE). Windows OCR can be used freely by an app running on the customer's Windows (nothing to redistribute). |
| **cost** | Free. Optional: Baidu commercial support/AI Studio cloud; Windows OCR included with Windows (TextRecognizer requires Copilot+ PC hardware). |
| **business_model_reference** | Not competitors. Baidu uses PaddleOCR as open-source funnel for PaddlePaddle/Baidu AI Cloud (paid APIs, AI Studio). RapidOCR: community, donations/backers. Microsoft: OS feature to promote Copilot+ PCs and Windows AI platform. Reference: ABBYY FineReader Engine and Acrobat OCR are paid; these give comparable printed-text OCR for free. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | **render**: No (consume images; PDF pages must be rasterized by PYDEF, e.g. with pypdfium2).<br>**annotate**: No.<br>**page_ops**: Indirect: text-line orientation classifier and PaddleOCR document orientation/unwarping models (PP-LCNet doc orientation, UVDoc) can drive auto-rotate/deskew.<br>**text_edit**: No.<br>**forms**: No (PaddleOCR PP-ChatOCR/KIE pipelines can extract key fields, not fill forms).<br>**signatures**: No.<br>**ocr**: Yes - core. PaddleOCR/RapidOCR: text detection + line recognition with polygons, confidence, optional word/char boxes (RapidOCR return_word_box), angle classification; PP-OCRv6 single multilingual model (ch, en, ja + 46 Latin-script languages including pt). PaddleOCR 3 also offers PP-StructureV3 (layout, tables, formulas, reading order to Markdown/JSON) and PaddleOCR-VL. Windows.Media.Ocr: lines/words with bounding boxes per installed language (pt-PT available as Windows OCR capability Language.OCR~~~pt-PT); max image dimension 10000 px. TextRecognizer (Windows AI): lines, words, polygons, confidence, NPU-accelerated.<br>**conversion**: PaddleOCR 3 PP-StructureV3 / doc-parser: image/PDF to Markdown/JSON (and doc2md extra to DOCX/PPTX/XLSX inputs); RapidOCR: OCR only (sister projects RapidTable, RapidLayout, RapidDoc for structure). Windows OCR: none.<br>**compare**: No.<br>**redaction**: No (but word boxes enable PYDEF to locate text in scanned pages for true redaction of image regions). |
| **text_edit_depth** | None - these engines only output text and coordinates; PYDEF must create the invisible text layer itself (e.g. via OCRmyPDF plugin hook, pikepdf/fpdf2 or pdf-lib) or feed boxes into its own editor. |
| **redaction_type** | Not applicable; provides coordinates that a redaction module can use to burn out image regions in scanned PDFs. |
| **compare_capability** | None. |
| **ai_capabilities** | OCR only. PaddleOCR 3 adds PP-ChatOCRv4 (key information extraction using an external LLM such as ERNIE, requires API/LLM) and PaddleOCR-VL (VLM document parser, see separate VLM item). No summarization/Q&A in RapidOCR or Windows OCR. |
| **standards_compliance** | None directly (no PDF/A/UA/PAdES). Output is text + boxes; PDF/A text layers must be produced by PYDEF/OCRmyPDF. |
| **pt_eid_integration** | None (out of scope). |
| **language** | PaddleOCR: Python (plus C++ deploy, serving); RapidOCR: Python package plus C++, Java, C#, Go, Rust-style community ports and ONNX models usable from any ONNX Runtime binding; Windows OCR: WinRT API (C#, C++/WinRT; Python via pywinrt 'winrt-Windows.Media.Ocr', 'winui3-Microsoft.Windows.AI.Imaging', or the small 'winocr' wrapper; also callable from PowerShell). |
| **process_model** | RapidOCR/onnxruntime: in-process Python (ONNX Runtime sessions are thread-safe for concurrent Run calls; RapidOCR 3.10 locks lazy model load); recommended in a background worker process to keep UI responsive and cap RAM. PaddleOCR with PaddlePaddle: in-process but heavy, better as separate worker/sidecar (or PaddleX serving HTTP). Windows OCR: in-process WinRT call via pywinrt (async, requires apartment init); no extra process; TextRecognizer may need packaged app context. |
| **inference_runtime** | RapidOCR: ONNX Runtime (default; CPU, CUDA, DirectML, CANN, CoreML EPs), OpenVINO, PaddlePaddle, PyTorch, TensorRT, MNN. PaddleOCR 3: PaddlePaddle (default), ONNX Runtime and Hugging Face Transformers via 'engine' option (3.5+), OpenVINO/TensorRT via high-performance inference plugin. Windows: built-in Windows.Media.Ocr engine (CPU) and Windows AI APIs on NPU (Windows ML stack). |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **limitations** | RapidOCR/PaddleOCR return text lines and boxes but no PDF text layer, no layout reading order (unless PP-StructureV3/RapidLayout), one language model per run in Docling's integration; PP-OCRv6 is multilingual so pt+en in one pass is fine. Handwriting support limited compared with VLMs. PaddleOCR full stack (PaddlePaddle + PaddleX) is heavy, has dependency conflicts and no Windows arm64; default model download from Chinese CDNs. Windows.Media.Ocr: requires language pack (admin install), limited accuracy on low-quality scans, no tables/layout, max 10000 px images, line grouping sometimes poor; TextRecognizer only on NPU Copilot+ PCs (cannot be the default for all office PCs) and needs Windows App SDK/package identity. |
| **build_vs_buy_score** | Use, do not build: integrating RapidOCR is ~1-3 days (raster -> OCR -> text layer); training own OCR is infeasible. Windows OCR is a zero-cost fallback requiring ~1 day of pywinrt glue. |
| **pydef_role** | RapidOCR: USE as the preferred modern OCR engine alongside/instead of Tesseract - Apache-2.0 code and Apache-2.0 PP-OCRv6 weights, ONNX Runtime (MIT) CPU by default with optional DirectML/OpenVINO acceleration, x64+arm64 wheels, ~100 MB footprint; bundle PP-OCRv6 small (pt included) offline and expose it via an OCRmyPDF OCR-engine plugin or PYDEF's own text-layer writer. PaddleOCR 3: OPTIONAL/reference - use its official ONNX exports and PP-StructureV3 ideas, but avoid shipping PaddlePaddle runtime by default (size, no arm64, CVE history); could be an optional 'advanced layout' download. Windows.Media.Ocr: OPTIONAL zero-footprint fallback ('quick OCR' / screenshot-to-text, low-end PCs) using the installed pt-PT recognizer, with a check of AvailableRecognizerLanguages and guidance to install the language pack. Windows AI TextRecognizer: OPTIONAL accelerator on Copilot+ PCs only, behind feature detection (GetReadyState). Always ship models locally and disable automatic downloads for GDPR. |

### Outras informações

**sources**:
- https://github.com/PaddlePaddle/PaddleOCR/releases
- https://www.paddleocr.ai/latest/en/version3.x/algorithm/PP-OCRv6/PP-OCRv6.html
- https://www.paddleocr.ai/latest/en/version3.x/inference_deployment/local_inference/inference_engine.html
- https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- https://github.com/RapidAI/RapidOCR/releases
- https://github.com/RapidAI/RapidOCR/blob/main/python/MODEL_LICENSES.md
- https://github.com/RapidAI/RapidOCR/blob/main/python/rapidocr/default_models.yaml
- https://github.com/RapidAI/RapidOCR/issues/739
- https://pypi.org/project/rapidocr/
- https://pypi.org/project/onnxruntime/
- https://docling-project.github.io/docling/concepts/OCR/
- https://learn.microsoft.com/en-us/windows/ai/apis/text-recognition
- https://learn.microsoft.com/en-us/windows/ai/apis/imaging-api-ref
- https://learn.microsoft.com/en-us/windows/powertoys/text-extractor
- https://pypi.org/project/winrt-Windows.Media.Ocr/
- https://pypi.org/project/winocr/

### Campos incertos (omitidos)

- accuracy_benchmark
- api_maturity
- language_support_pt
- model_footprint
- offline_privacy
- packaging_footprint
- security_posture
- transitive_license_risk
- windows_support

---

## 11 VLM OCR models: PaddleOCR-VL (1.0/1.5/1.6), olmOCR-2, dots.ocr (and dots.mocr), DeepSeek-OCR (1 and 2), GLM-OCR

### Informação básica

| Campo | Valor |
|---|---|
| **name** | VLM OCR models: PaddleOCR-VL (1.0/1.5/1.6), olmOCR-2, dots.ocr (and dots.mocr), DeepSeek-OCR (1 and 2), GLM-OCR |
| **category** | Premium / AI OCR and document parsing (vision-language models for handwriting, complex layouts, tables, formulas) |
| **maintainer** | PaddleOCR-VL: Baidu PaddlePaddle team; olmOCR-2: Allen Institute for AI (Ai2); dots.ocr / dots.mocr: rednote hi lab (Xiaohongshu; Xingyin Information Technology (Shanghai) Co., Ltd., now published as dots-studio / studio-dots-ai); DeepSeek-OCR / DeepSeek-OCR-2: DeepSeek AI; GLM-OCR: Zhipu AI (Z.ai, zai-org) |
| **latest_version** | PaddleOCR-VL-1.6 (0.9B, released 2026-05-28, official GGUF 2026-05-29; earlier PaddleOCR-VL 2025-10-16 and VL-1.5 2026-01-28); olmOCR-2-7B-1025 / -FP8 (2025-10-21, toolkit olmocr v0.4.27 2026-03-12); dots.ocr (1.7B LLM, 2025-07-30, weights updated 2025-10-31) and dots.mocr (2026-03-19); DeepSeek-OCR (3B, 2025-10-20) and DeepSeek-OCR-2 (3B, 2026-01-27); GLM-OCR (0.9B, 2026-01-30, tech report 2026-03, SDK v0.1.5 2026-04-08, weights updated 2026-09-11) |
| **activity** | Very fast-moving field (new SOTA every 2-4 months). PaddleOCR-VL: Baidu iterates every ~4 months (1.0 -> 1.5 -> 1.6) with papers and GGUF; high activity. olmOCR: Ai2 shipped 4 model versions in 2025 but no new model since Oct 2025; toolkit last release Mar 2026 (slowing). dots.ocr: repo last pushed Mar 2026; team moved to dots.mocr and other models - moderate risk of abandonment. DeepSeek-OCR: research releases (v1 Oct 2025, v2 Jan 2026), repos mostly static after release (~24k and ~3.5k stars). GLM-OCR: SDK repo active (pushed 2026-10-14, ~7.5k stars), commercial API backing at Z.ai. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | PaddleOCR-VL 1.0/1.5/1.6 weights and code: Apache-2.0; olmOCR-2 weights: Apache-2.0 (base Qwen2.5-VL-7B-Instruct Apache-2.0), olmocr toolkit: Apache-2.0; dots.ocr: code MIT, weights tagged MIT but governed by custom 'dots.ocr LICENSE AGREEMENT' (MIT-based with extra terms); DeepSeek-OCR: MIT (code and weights); DeepSeek-OCR-2: Apache-2.0; GLM-OCR weights: MIT, SDK repo Apache-2.0, bundled layout model PP-DocLayoutV3 Apache-2.0 |
| **license_scope** | Code vs weights vs runtime differ: (1) PaddleOCR-VL - all Apache-2.0 (weights, PaddleOCR pipeline, GGUF); runtime PaddlePaddle/vLLM/llama.cpp (MIT)/transformers Apache-2.0. (2) olmOCR-2 - weights Apache-2.0, fine-tuned from Qwen2.5-VL-7B (Apache-2.0); toolkit Apache-2.0 but shells out to poppler-utils (GPL-2.0/3.0) for PDF rendering and uses vLLM (Apache-2.0, Linux). (3) dots.ocr - GitHub code MIT; model materials under 'dots.ocr LICENSE AGREEMENT' (effective 2025-08-08): broad commercial grant incl. proprietary products and SaaS, BUT adds acceptable-use policy (license auto-terminates on breach), GDPR/sensitive-data processing conditions, ban on unauthorized digitization/bulk scanning of copyrighted publications, 'Built with dots.ocr' notice for modified weights, PRC governing law with Hangzhou arbitration, and licensor may revise the agreement with 90 days to migrate or rights terminate. (4) DeepSeek-OCR MIT / DeepSeek-OCR-2 Apache-2.0 - require trust_remote_code custom modeling code (same license). (5) GLM-OCR - MIT weights; cloud Z.ai API under separate commercial terms (not needed for local use). |
| **license_obligations** | Apache-2.0 models (PaddleOCR-VL, olmOCR-2, DeepSeek-OCR-2, PP-DocLayoutV3): keep LICENSE/NOTICE, attribution, state modifications. MIT (DeepSeek-OCR, GLM-OCR): keep copyright and permission notice. dots.ocr: MIT notice + retain all attribution notices, comply with AUP and data-protection clauses, display 'Built with dots.ocr' if distributing fine-tuned weights, accept PRC law/arbitration and unilateral revisions. No user-count or revenue caps on any of the five (unlike excluded alternatives such as Datalab Chandra/Surya - modified OpenRAIL-M with revenue thresholds, or Qwen 'research' variants). |
| **license_change_history** | Stable so far: PaddleOCR-VL Apache-2.0 since 1.0; olmOCR Apache-2.0 since launch (Feb 2025); DeepSeek switched from MIT (OCR v1) to Apache-2.0 (OCR-2); dots.ocr added its custom 'LICENSE AGREEMENT' in Aug 2025 on top of MIT (a de facto tightening) and reserves right to revise it; GLM-OCR MIT since Jan 2026. Future risk: highest for dots.ocr (unilateral revision clause), low for Apache/MIT releases already published (existing versions stay licensed). |
| **can_be_sold** | PaddleOCR-VL, olmOCR-2, DeepSeek-OCR/OCR-2, GLM-OCR: yes (Apache-2.0/MIT, attribution). dots.ocr/dots.mocr: with conditions (custom agreement: AUP, GDPR clauses, PRC law, revision/termination risk) - not recommended for a sold product. |
| **business_model_reference** | Open-weight releases used as marketing/funnel for vendor clouds (Baidu AI Cloud, Z.ai API, DeepSeek platform) or research (Ai2 non-profit). Competing commercial products: Mistral OCR API (~USD 1-2 per 1,000 pages), Azure Document Intelligence, Google Document AI, ABBYY, Adobe Acrobat AI Assistant (subscription add-on). Datalab Chandra offers open weights but requires paid license above revenue thresholds - illustrates why PYDEF must check weight licenses. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | **render**: No (consume page images; PYDEF must rasterize PDFs, e.g. pypdfium2 at 150-200 dpi / ~1-1.6 MP per page).<br>**annotate**: No.<br>**page_ops**: Limited: some detect page rotation (olmOCR-2 outputs rotation correction metadata; PaddleOCR-VL pipeline has doc orientation + unwarping models).<br>**text_edit**: No.<br>**forms**: No form editing; can read filled/handwritten forms into text/JSON; GLM-OCR and PaddleOCR-VL-1.5+ support prompt-based information extraction / key-value output.<br>**signatures**: No (may transcribe or ignore signature images; PaddleOCR-VL-1.5 adds seal/stamp recognition).<br>**ocr**: Yes - core. End-to-end page or region transcription with reading order to Markdown/HTML/JSON; handles handwriting (olmOCR-2, DeepSeek-OCR, dots.ocr, PaddleOCR-VL to varying degree), multi-column layouts, tables (HTML/Markdown), formulas (LaTeX), charts, headers/footers detection. dots.ocr and PaddleOCR-VL output layout boxes + categories; GLM-OCR and PaddleOCR-VL use a separate layout detector (PP-DocLayoutV2/V3) then parallel region recognition; olmOCR-2 and DeepSeek-OCR are whole-page models. Word-level coordinates for an invisible PDF text layer are generally NOT provided (only block/line boxes at best).<br>**conversion**: PDF/image to Markdown, HTML tables, LaTeX and structured JSON - good base for PDF to Word (via Pandoc/python-docx) and for RAG/AI features.<br>**compare**: No.<br>**redaction**: No (block boxes could help locate regions, but not precise enough for word-level redaction). |
| **text_edit_depth** | None. Outputs text/structure only; PYDEF would need its own text-layer placement (e.g. align VLM text to classical OCR word boxes) for searchable PDFs. |
| **redaction_type** | Not applicable. |
| **compare_capability** | None. |
| **ai_capabilities** | Document parsing/OCR; prompt-driven extraction (GLM-OCR info-extraction prompts returning JSON, PaddleOCR-VL-1.5 text spotting/seal recognition, DeepSeek-OCR 'free OCR'/'grounding' and chart parsing). No summarization, Q&A or translation built in - outputs feed a separate LLM in PYDEF. Risk: VLMs can hallucinate or skip text (olmOCR fixed blank-page hallucinations in v0.3), so confidence/QA needed for legal documents. |
| **standards_compliance** | None (no PDF/A, PDF/UA, PAdES). Structured output (headings, tables, reading order) can assist generating PDF/UA tags or accessible Word documents. |
| **pt_eid_integration** | None (out of scope). |
| **language** | Python (PyTorch/transformers, vLLM, SGLang, PaddlePaddle); model weights usable from C++ via llama.cpp (GGUF) and from any language through OpenAI-compatible HTTP servers (vLLM, llama-server, Ollama). |
| **api_maturity** | Research-grade to early-production. PaddleOCR-VL: best packaged (PaddleOCR 3 PaddleOCRVL pipeline API, CLI, Docker, vLLM/llama.cpp backends via vl_rec_backend). GLM-OCR: official SDK (glmocr parse, Python GlmOcr class) v0.1.x - pre-1.0. olmOCR: mature batch pipeline (olmocr CLI, Docker, OpenAI-compatible server mode) oriented to Linux GPU clusters. DeepSeek-OCR/OCR-2: reference scripts with trust_remote_code, pinned torch 2.6 / CUDA 11.8 / flash-attn 2.7.3 - fragile. dots.ocr: reference repo with vLLM/HF scripts, stale since Mar 2026. Prompts and output formats differ per model and change between versions. |
| **process_model** | Out-of-process sidecar strongly recommended: run llama-server / Ollama / vLLM as a local HTTP server (OpenAI-compatible) and call from PYDEF's Python backend; isolates GPU memory, crashes and CUDA dependencies. In-process transformers is possible but loads PyTorch (~2-3 GB) into the app process and is not thread-safe for concurrent generation without batching. |
| **inference_runtime** | PaddleOCR-VL: PaddlePaddle, vLLM, SGLang, transformers (>=5), llama.cpp/Ollama/LM Studio (official GGUF). olmOCR-2: vLLM (official), transformers, any OpenAI-compatible server; FP8 build for Ada/Hopper GPUs. dots.ocr: vLLM (official, upstreamed), transformers. DeepSeek-OCR/OCR-2: transformers (trust_remote_code + flash-attn), vLLM (upstream), Ollama (OCR v1), community GGUF. GLM-OCR: vLLM, SGLang, Ollama, transformers, mlx-vlm (Apple). No ONNX Runtime/Windows ML official exports. |
| **offline_privacy** | All can run 100% locally with no telemetry once weights are downloaded (vLLM has opt-out usage stats - set VLLM_NO_USAGE_STATS=1 / DO_NOT_TRACK=1; Ollama local). GDPR: local inference keeps documents on-premises; avoid vendor cloud APIs (Z.ai, Baidu, DeepSeek - data transfer to China) for client documents. dots.ocr license itself imposes GDPR-related obligations on the licensee. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **limitations** | GPU dependency (olmOCR-2 needs >=12 GB NVIDIA; others usable but slow on CPU) - typical office PCs without discrete GPU will get seconds-to-minutes per page. Large downloads (1-16 GB). Hallucination/omission risk unacceptable without review for legal texts. No word-level boxes for searchable PDF text layers (need hybrid with RapidOCR/Tesseract). Windows-native fast serving (vLLM) unavailable; must rely on llama.cpp/Ollama GGUF where support varies by model. Fast obsolescence - SOTA changes every few months, prompts/formats change. pt-PT quality unbenchmarked; GLM-OCR does not officially list Portuguese; olmOCR English-centric. dots.ocr custom license unsuitable for a sold product. |
| **build_vs_buy_score** | Use open weights, do not train: integrating one model through llama.cpp/Ollama sidecar ~1-2 weeks (download manager, GPU detection, prompts, Markdown-to-text-layer alignment). Training a comparable VLM is out of reach. Buying cloud APIs is cheaper short-term but conflicts with offline/GDPR positioning. |
| **pydef_role** | OPTIONAL premium 'AI OCR / Smart Convert' add-on, never a base dependency. Recommended: (1) PaddleOCR-VL-1.6 (Apache-2.0, 0.9B, 109 languages incl. Portuguese, official GGUF for llama.cpp on Windows CPU/CUDA/Vulkan) as the primary VLM for handwriting, complex layouts and PDF->Markdown/Word; (2) GLM-OCR (MIT, 0.9B, top OmniDocBench) as alternative for tables/formulas once Portuguese quality is validated; (3) olmOCR-2 (Apache-2.0, 7B) only for users with >=12 GB NVIDIA GPU or an on-prem server mode, calling the model directly (not the poppler-based toolkit); (4) DeepSeek-OCR/OCR-2 as reference/benchmark candidates (MIT/Apache) - fragile Windows stack; (5) AVOID dots.ocr/dots.mocr in the sold product due to the custom license (AUP, PRC law, unilateral revision). Architecture: models downloaded on demand into user data folder, served by a bundled llama-server (MIT) sidecar on localhost, pages rasterized with pypdfium2, results merged with RapidOCR/Tesseract word boxes to build the invisible text layer; build an internal pt-PT test set (contracts, faturas, handwritten notes) to choose the model. |

### Outras informações

**sources**:
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6-GGUF
- https://arxiv.org/abs/2510.14528
- https://arxiv.org/abs/2601.21957
- https://arxiv.org/abs/2606.03264
- https://huggingface.co/allenai/olmOCR-2-7B-1025
- https://github.com/allenai/olmocr
- https://huggingface.co/dots-studio/dots.ocr
- https://huggingface.co/dots-studio/dots.ocr/blob/main/dots.ocr%20LICENSE%20AGREEMENT
- https://github.com/studio-dots-ai/dots.ocr
- https://huggingface.co/deepseek-ai/DeepSeek-OCR
- https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- https://huggingface.co/zai-org/GLM-OCR
- https://github.com/zai-org/GLM-OCR
- https://arxiv.org/pdf/2603.01840
- https://www.codesota.com/ocr/benchmark/olmocr-bench
- https://benchmarklist.com/benchmarks/olmocr_bench/
- https://regolo.ai/?p=2301
- https://lilting.ch/en/articles/glm-ocr-document-parsing-layout
- https://codersera.com/blog/run-deepseek-ocr-locally-complete-2025-guide/amp/

### Campos incertos (omitidos)

- accuracy_benchmark
- cost
- language_support_pt
- model_footprint
- packaging_footprint
- security_posture
- transitive_license_risk
- windows_support

---

## 12 Docling + MarkItDown + OpenDataLoader PDF

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Docling + MarkItDown + OpenDataLoader PDF |
| **category** | Structured conversion / AI-ready extraction (PDF and Office to Markdown/JSON/HTML; layout, tables, reading order; auto-tagging for accessibility) |
| **maintainer** | Docling: IBM Research Zurich, hosted by LF AI & Data Foundation (docling-project); MarkItDown: Microsoft (AutoGen team, microsoft/markitdown); OpenDataLoader PDF: Hancom, Inc. (opendataloader-project), built with Dual Lab (veraPDF developers) and PDF Association guidance |
| **latest_version** | Docling v2.142.1 (2026-10-23; docling-core 2.104.0, docling-parse 7.23.0, docling-ibm-models 4.0.4); MarkItDown v0.1.9 (2026-10-21); OpenDataLoader PDF v2.5.15 (2026-10-22; v2.0 relicensed to Apache-2.0 in March 2026) |
| **activity** | All three very active. Docling: ~69.5k stars, multiple releases per week (2.141 -> 2.142.1 within 3 days), large IBM team + community, LF AI governance - low abandonment risk. MarkItDown: ~192k stars, monthly releases but still 0.1.x (pre-1.0), maintained by a small Microsoft team with many community PRs. OpenDataLoader PDF: ~30k stars, releases every few days in Oct 2026, corporate-backed by Hancom (open-core) - moderate risk that new features land only in enterprise edition. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | Docling: MIT (docling, docling-core, docling-parse, docling-ibm-models); MarkItDown: MIT; OpenDataLoader PDF: Apache-2.0 (since v2.0, previously MPL-2.0) |
| **license_scope** | Code: MIT / MIT / Apache-2.0. Models: Docling layout models (docling-layout-heron, egret) Apache-2.0, TableFormer/docling-models CDLA-Permissive-2.0 + Apache-2.0, Granite-Docling-258M VLM Apache-2.0, OCR via RapidOCR PP-OCR weights Apache-2.0; downloaded from Hugging Face. MarkItDown: no models of its own; optional cloud services (Azure Document Intelligence, Azure Content Understanding, LLM image captioning via OpenAI-compatible client, markitdown-ocr plugin using an LLM) are governed by those services' commercial terms. OpenDataLoader: Java core Apache-2.0 bundling veraPDF components that Hancom distributes under MPL-2.0 (chosen from veraPDF's GPLv3/MPLv2 dual license); 'hybrid' AI mode uses Docling (MIT) + EasyOCR (Apache-2.0); PDF/UA-1/2 export and accessibility studio are proprietary enterprise add-ons. |
| **license_obligations** | MIT: keep copyright + permission notices (Docling, MarkItDown, many deps). Apache-2.0: include LICENSE and NOTICE (OpenDataLoader NOTICE + THIRD_PARTY_NOTICES, Docling/RapidOCR models), state changes. MPL-2.0 (veraPDF jars inside OpenDataLoader): provide source of the MPL files (available upstream) and notices; no effect on PYDEF proprietary code. CDLA-Permissive-2.0 (TableFormer weights): include license text when redistributing weights. CDDL-1.1 (JAXB/Jakarta Activation in OpenDataLoader): file-level, ship notices. No user/revenue limits in open-source editions. |
| **license_change_history** | Docling: MIT since 2024; donated to LF AI & Data in 2025 (governance change, license unchanged). MarkItDown: MIT since Dec 2024. OpenDataLoader PDF: MPL-2.0 (2025) -> Apache-2.0 for v2.0 (commit 2026-03-10) - a liberalization; open-core model means future premium features may stay closed (risk of 'feature-gating', not of relicensing existing releases). |
| **can_be_sold** | Yes. Docling (MIT) and MarkItDown (MIT): yes with notices. OpenDataLoader PDF core (Apache-2.0, veraPDF parts MPL-2.0): yes with NOTICE files; PDF/UA export requires buying Hancom's enterprise add-on. |
| **business_model_reference** | Docling: IBM open-source strategy feeding Red Hat AI / watsonx (enterprise support via Red Hat). MarkItDown: Microsoft free tool promoting Azure AI services (Document Intelligence) and MCP ecosystem. OpenDataLoader: Hancom open-core - free extraction + auto-tagging (Apache-2.0), paid PDF/UA export and remediation studio; competes with Adobe Acrobat 'Make Accessible' / Adobe PDF Accessibility Auto-Tag API (paid), CommonLook, axesPDF, ABBYY. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **text_edit_depth** | None - read/convert only. Structured outputs (DoclingDocument, OpenDataLoader JSON with bboxes) can drive PYDEF's PDF-to-Word export and reflow-style editing indirectly. |
| **redaction_type** | Not applicable. OpenDataLoader includes 'AI safety' filters that strip hidden text/prompt-injection content from extracted output, which is related to hidden-text hygiene but is not redaction. |
| **compare_capability** | None natively; normalized Markdown/JSON outputs make text-level diffing (difflib) between document versions easy to build. |
| **ai_capabilities** | Docling: picture description and classification (local VLM or remote API), formula/code understanding, chunking + integrations (LangChain, LlamaIndex, Haystack, CrewAI, MCP server 'docling-mcp'); no built-in summarization/Q&A. MarkItDown: designed as LLM pre-processor; optional LLM image captions; MCP server (markitdown-mcp). OpenDataLoader: chart/image description (hybrid), prompt-injection filtering, LangChain loader, bounding boxes for source citations. Summaries, Q&A with citations and NER must be built by PYDEF on top. |
| **pt_eid_integration** | None (out of scope). |
| **language** | Docling: Python (C++ docling-parse core); MarkItDown: Python; OpenDataLoader PDF: Java core with Python (pip opendataloader-pdf, spawns JVM), Node.js and Java SDKs. |
| **api_maturity** | Docling: rich, typed API (DocumentConverter, PdfPipelineOptions, DoclingDocument pydantic model), extensive docs, plugin system for OCR; very frequent releases occasionally change defaults - pin versions. MarkItDown: tiny API (MarkItDown().convert(path).text_content), plugin interface, but 0.1.x and output not structured (Markdown only). OpenDataLoader: simple convert() API and CLI with many output options, JSON schema documented; v2.x rapidly evolving; Python API is a thin JVM launcher. |
| **inference_runtime** | Docling: PyTorch (default), ONNX Runtime (onnxruntime extra and RapidOCR), MLX on Apple, vLLM/transformers/remote API for VLM pipeline. MarkItDown: ONNX Runtime (magika) only. OpenDataLoader: none in local mode (Java heuristics); hybrid uses Docling's PyTorch/ONNX stack. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **build_vs_buy_score** | Use, do not build: layout analysis + table structure + reading order + auto-tagging represent years of R&D; integration effort ~1-2 weeks for Docling as 'PDF to Word/Markdown/AI' backend and ~1 week for OpenDataLoader auto-tagging. Building PDF/UA export in-house on top of OpenDataLoader Tagged PDF + veraPDF validation is possible but significant (months); alternative is licensing Hancom enterprise or Adobe Auto-Tag API. |
| **pydef_role** | Docling: USE as the main structured-conversion engine for 'Export to Word/Markdown/JSON' and as the ingestion layer for PYDEF's AI features (RAG, Q&A with citations, summaries) - MIT, local, OCR-pluggable (configure RapidOCR PP-OCRv6 with 'pt'), run as a background worker or docling-serve sidecar, ship models offline via artifacts_path; consider torch-free/onnxruntime installs to cut size. OpenDataLoader PDF: USE (optional module) for accessibility - 'Make Accessible / Auto-tag' producing WTPDF Tagged PDFs, plus fast deterministic local extraction with bounding boxes for citations; share one bundled JRE with veraPDF for validation; evaluate the enterprise add-on only if certified PDF/UA export becomes a product requirement. MarkItDown: OPTIONAL/lightweight helper for quick Office/HTML/EML-to-Markdown feeding the LLM (small footprint) - disable all cloud converters (Azure, YouTube, audio, URL fetch) and never expose its MCP server; do not use it for PDF fidelity. Comply with MIT/Apache NOTICE and MPL-2.0 (veraPDF) obligations; no AGPL dependencies (no PyMuPDF/Ghostscript). |

### Outras informações

**sources**:
- https://github.com/docling-project/docling/releases
- https://github.com/docling-project/docling/blob/main/docs/getting_started/installation.md
- https://pypi.org/project/docling/
- https://pypi.org/project/docling-slim/
- https://huggingface.co/docling-project/docling-layout-heron
- https://huggingface.co/docling-project/docling-models
- https://huggingface.co/ibm-granite/granite-docling-258M
- https://docling-project.github.io/docling/concepts/OCR/
- https://github.com/microsoft/markitdown/releases
- https://pypi.org/project/markitdown/
- https://www.ox.security/research-news/markitdown-mcp-exposes-developer-machines-to-file-theft/
- https://petri.com/?p=773562
- https://aviatrix.ai/threat-research-center/otto-support-ssrf-token-passthrough-with-mcp
- https://github.com/opendataloader-project/opendataloader-pdf
- https://github.com/opendataloader-project/opendataloader-pdf/blob/main/THIRD_PARTY/THIRD_PARTY_LICENSES.md
- https://github.com/opendataloader-project/opendataloader-bench
- https://pypi.org/project/opendataloader-pdf/
- https://opendataloader.org/docs/tagged-pdf-collaboration

### Campos incertos (omitidos)

- accuracy_benchmark
- capabilities.forms
- cost
- language_support_pt
- limitations
- model_footprint
- offline_privacy
- packaging_footprint
- process_model
- security_posture
- standards_compliance
- transitive_license_risk
- windows_support

---

## 13 Office conversion stack: LibreOffice headless (+ unoserver) + python-docx + pdfplumber / Camelot / img2table (+ openpyxl/XlsxWriter); pdf2docx explicitly avoided

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Office conversion stack: LibreOffice headless (+ unoserver) + python-docx + pdfplumber / Camelot / img2table (+ openpyxl/XlsxWriter); pdf2docx explicitly avoided |
| **category** | Conversion (PDF <-> Word/Excel, Office -> PDF, table extraction) |
| **maintainer** | LibreOffice: The Document Foundation (TDF) and its ecosystem (Collabora, allotropia, volunteers). unoserver: unoconv GitHub org (Lennart Regebro). python-docx: Steve Canny / python-openxml. pdfplumber: Jeremy Singer-Vine (jsvine); pdfminer.six: pdfminer community. Camelot: camelot-dev community (originally Vinayak Mehta / Atlan). img2table: Xavier Canton (xavctn, single maintainer). pdf2docx (the component to avoid): Artifex Software, which states it no longer actively develops or maintains it. |
| **latest_version** | LibreOffice 26.8 (released 2026-08-26; 7 maintenance updates planned until 2027-06-13; the 26.2.x and 25.8.x branches still receive security fixes). unoserver 3.7 (2026-06-10). python-docx 1.2.0 (2025-06-16). pdfplumber 0.11.10 (2026-06-15, pins pdfminer.six 20260107). camelot-py 2.0.0 (2026-06-04). img2table 2.0.0 (2026-05-10). openpyxl 3.1.5 (2024-06-28). pypdfium2 5.14.0 (2026-10-04). For reference, pdf2docx 0.5.13 (2026-05-01). |
| **activity** | LibreOffice: very active, with a six-monthly major release cadence (YY.2 / YY.8) and frequent point releases. Abandonment risk is negligible. pdfplumber (~10.8k stars): steady releases (0.11.8 Nov-2025, 0.11.9 Jan-2026, 0.11.10 Jun-2026), but mostly a single maintainer. Camelot (~3.8k stars): revived community project with a large 2.0 rewrite (playa-pdf backend, auto/ml flavors) in Jun-2026 and commits still landing in Oct-2026. img2table (~900 stars): active (1.3.0, 1.4.0, 1.4.1, 1.4.2, then the 2.0.0 rewrite), but bus factor 1. python-docx: slow but alive; 1.2.0 in Jun-2025 added comments support, with no release since. openpyxl: stagnant since 2024 but stable; XlsxWriter (BSD-2-Clause) is an actively maintained write-only alternative. unoserver: small but maintained. pdf2docx: Artifex declared it unmaintained (community PRs only). |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | LibreOffice: MPL-2.0 (some legacy code dual MPL-2.0/LGPL-3.0+; bundled third-party libraries under their own licenses). unoserver, python-docx, pdfplumber, pdfminer.six, camelot-py, img2table, playa-pdf, openpyxl: MIT. pypdfium2: Apache-2.0 or BSD-3-Clause (PDFium is BSD-3-Clause/Apache-2.0). XlsxWriter: BSD-2-Clause. OpenCV 4.5+: Apache-2.0. pdf2docx: MIT as of 2026 (copyright Artifex), but it hard-depends on PyMuPDF (AGPL-3.0 or Artifex commercial). |
| **license_obligations** | MIT/BSD/Apache components: keep copyright and license texts in a THIRD-PARTY-NOTICES file; Apache-2.0 additionally requires preserving NOTICE files. MPL-2.0 (LibreOffice): file-level copyleft. If you ship unmodified LibreOffice binaries you must include the license and tell recipients where the corresponding source can be obtained. If you modify MPL files you must publish those files. Your own code is unaffected because it talks to soffice over UNO or the CLI. LibreOffice also ships many third-party libraries (LGPL, GPL with exceptions, and the poppler-based PDF import helper under GPL). Redistributing the whole unmodified suite as a separate program is 'mere aggregation' and acceptable, but it brings its own lengthy notice file. There are no user or revenue caps on any component. |
| **transitive_license_risk** | HIGH for pdf2docx: even though pdf2docx itself became MIT, it requires PyMuPDF>=1.26.7 (AGPL-3.0 or Artifex commercial), so 'avoid pdf2docx' remains correct. Camelot: versions <1.0 used Ghostscript (AGPL) for lattice image conversion. 1.0.x still offered a ghostscript backend next to pdfium. 2.0.0 depends only on pypdfium2 + playa-pdf + opencv-python-headless, so pin camelot-py>=2.0 and never install the ghostscript extra. img2table: older versions relied on PyMuPDF; 1.4.0 'migrated PDF library to pypdfium2 for licence compliance', so pin >=1.4 (2.0.0 recommended). img2table depends on opencv-contrib-python (the non-headless wheel bundles Qt/FFmpeg, LGPL), so prefer the headless contrib wheel. LibreOffice: the PDF import (Draw) uses poppler (GPL) in an out-of-process helper, which is fine for aggregation but means 'PDF -> DOCX via LibreOffice' relies on GPL code. Do not modify or link it. No Ghostscript or PyMuPDF is needed anywhere else in this stack. |
| **license_change_history** | pdf2docx: moved from AGPL/commercial dual licensing via Artifex to MIT (copyright Artifex 2026) together with an end-of-maintenance notice, which does not remove the PyMuPDF AGPL dependency. img2table: moved its PDF backend from PyMuPDF to pypdfium2 for license reasons in 1.4.0. Camelot 2.0: dropped pypdf + pdfminer.six in favor of playa-pdf (MIT). LibreOffice: MPL-2.0 since 2012, with no sign of change. MIT tools carry low relicensing risk; a future relicense could only affect new versions, and old versions remain usable. |
| **can_be_sold** | Yes, with conditions: python-docx, pdfplumber, Camelot >=2.0, img2table >=1.4, openpyxl/XlsxWriter and unoserver can be embedded freely with attribution. LibreOffice can be shipped or required as a separate, unmodified sidecar program, subject to MPL-2.0 notices and source pointers and without using TDF trademarks. No for pdf2docx, unless you buy a PyMuPDF commercial license from Artifex. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | render: none (use pypdfium2 elsewhere in PYDEF); LibreOffice can render Office docs to PDF/PNG. annotate: none. page_ops: none. text_edit: python-docx edits DOCX content (paragraphs, runs, styles, tables, images, sections, headers/footers, comments since 1.2.0), with no PDF text editing. forms: none (LibreOffice can export PDF forms from Writer form controls). signatures: none (LibreOffice can sign PDF export, but use pyHanko instead). ocr: indirect, because img2table can use Tesseract/PaddleOCR/EasyOCR/docTR/RapidOCR for scanned tables and camelot[ml,ocr] supports scanned PDFs. conversion: (1) DOCX/DOC/ODT/RTF/XLSX/XLS/ODS/PPTX -> PDF with LibreOffice headless ('soffice --headless --convert-to pdf', with export options for PDF/A-1/2/3, PDF/UA tagging, image compression, bookmarks) or unoserver/unoconvert for a warm UNO server; (2) PDF -> XLSX via table extraction (pdfplumber .extract_tables(), Camelot lattice/network/hybrid/auto/ml flavors with Table.to_excel, img2table .to_xlsx with one worksheet per table and merged-cell handling) plus openpyxl/XlsxWriter; (3) PDF -> DOCX by reconstruction: pdfplumber/pdfminer.six chars and lines with fonts and positions + Camelot/img2table tables + python-docx writer; alternatively LibreOffice 'writer_pdf_import'/Draw import (low fidelity, text frames). Docling (MIT) is an optional structure-aware intermediate (DoclingDocument -> Markdown/HTML -> DOCX). compare: none. redaction: none. |
| **text_edit_depth** | For PDF: none (this stack converts, it does not edit PDFs). For DOCX: full structural editing through python-docx (reflowing document model; Word or LibreOffice reflows on open). PDF -> DOCX reconstruction quality determines editability. Rule-based rebuilding yields paragraphs with approximated fonts; subset or embedded PDF fonts are not transferred, so the DOCX references font names that must exist on the target PC. LibreOffice PDF import produces absolutely positioned text boxes (poor reflow). |
| **redaction_type** | Not applicable. Note: converting a redacted PDF to DOCX re-exposes nothing only if the redaction removed the underlying text. Visual overlay 'redactions' would leak into the converted DOCX/XLSX, so run conversion after true redaction. |
| **ai_capabilities** | None built in. Camelot 2.0 'ml' flavor uses a Table Transformer neural model for borderless tables (optional, heavy torch dependency). Can be combined with PYDEF's local LLM/Docling layout models for better PDF->DOCX structure (headings, reading order). |
| **standards_compliance** | LibreOffice PDF export generates PDF/A-1b, PDF/A-2b, PDF/A-3b and PDF/UA (tagged PDF, with a built-in accessibility check) and can produce hybrid PDFs and ODF/OOXML (ISO/IEC 29500 transitional; strict read). Generation only; no validation (use veraPDF separately). python-docx writes OOXML (ECMA-376). pdfplumber/Camelot/img2table read PDF 1.x/2.0 content but do not validate standards. |
| **pt_eid_integration** | Not applicable (no signature or eID functions). LibreOffice has its own PDF signing via Windows certificate store / NSS, which could technically use a Cartão de Cidadão certificate, but PYDEF should sign with pyHanko after conversion. |
| **language_support_pt** | Good for conversion: LibreOffice has full pt-PT UI, hyphenation and spell-check dictionaries (relevant to layout fidelity) and handles accented characters correctly. pdfplumber/Camelot extract Unicode text, so accents are fine when the PDF has a proper ToUnicode map; broken CMaps yield garbage and need OCR fallback. Tesseract 'por' traineddata exists for img2table OCR. Decimal comma ('1.234,56') and date formats in PT tables must be normalized by PYDEF before writing numeric Excel cells. |
| **language** | LibreOffice: C++ with UNO API (Python via bundled LibreOffice Python, Java, Basic); CLI soffice.exe. python-docx, pdfplumber, pdfminer.six, Camelot, img2table, openpyxl, unoserver: pure Python (img2table 2.0 moved hot paths to compiled extensions). pypdfium2: Python ctypes bindings to PDFium (C++). OpenCV: C++ with Python wheels. |
| **process_model** | LibreOffice: always a sidecar process (soffice.exe headless or a unoserver listener on localhost). Never in-process; restrict it to 127.0.0.1, run one queue per instance, and isolate per job to contain crashes and malicious docs. Python libs: in-process in the PYDEF Python backend. pdfplumber/pdfminer are pure Python and thread-safe per document object, but CPU-bound, so use multiprocessing. pypdfium2/PDFium is not thread-safe (serialize calls or use separate processes). Camelot 2.0 has a cpu_count cap for parallel runs; img2table 2.0 offers max_workers for concurrent pages. |
| **inference_runtime** | Not applicable for core tools (OpenCV image processing plus heuristics). Optional extras: PyTorch (Camelot ml), ONNX Runtime (RapidOCR), Paddle (PaddleOCR), Tesseract (C++). |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **limitations** | 1) There is no permissively licensed, high-fidelity PDF->DOCX converter. pdf2docx (PyMuPDF/AGPL) is the de facto open-source option and is excluded, so PYDEF must build a reconstruction pipeline (pdfplumber + table extractors + python-docx, optionally Docling layout) and will be weaker than Acrobat for complex layouts (multi-column, floating images, footnotes). 2) LibreOffice is large, has a single-instance-per-profile model and occasional hangs, and its PDF import yields text frames, not flowing text. 3) Word->PDF layout fidelity depends on fonts; ship or require metric-compatible fonts (Carlito/Caladea), or use MS Word via docx2pdf when present. 4) Scanned PDFs need OCR before any conversion. 5) Table extraction from borderless tables remains error-prone; give users a preview and manual column adjustment. 6) python-docx lacks high-level APIs for TOC, footnotes and fields. 7) PT numeric formats require normalization for Excel. 8) img2table and pdfplumber both have bus factor 1. |
| **build_vs_buy_score** | Office->PDF: buy-equivalent for free (LibreOffice), low effort (days). PDF->XLSX: medium effort (2-4 weeks for a robust UI with preview, flavor selection and PT number parsing), using Camelot/pdfplumber/img2table. PDF->DOCX: high effort (2-4+ months to reach 'good enough' fidelity). A commercial SDK (Aspose, Apryse, Solid Documents) or an Artifex PyMuPDF commercial license is the 'buy' alternative if fidelity becomes a sales blocker. Overall score: 6/10 build effort. |
| **pydef_role** | USE: LibreOffice headless via unoserver (sidecar, optional or on-demand install) for DOCX/XLSX/PPTX/ODT -> PDF (including PDF/A-2b and PDF/UA export) and for HTML/ODT -> DOCX as the last step of the PDF->Word pipeline. USE: python-docx (MIT) as the DOCX writer for PDF->Word reconstruction and for templated documents. USE: pdfplumber (MIT) as the primary text/char/line extractor feeding reconstruction, and for simple tables. USE: Camelot >=2.0 (MIT; lattice/network/auto) as the main PDF->Excel engine for digital PDFs. USE: img2table >=2.0 (MIT, pypdfium2 backend) for scanned or image tables with a local OCR backend (Tesseract/RapidOCR/PaddleOCR), exporting via XlsxWriter. OPTIONAL: Camelot 'ml' flavor and Docling (MIT) layout models for borderless tables and better reading order (downloadable add-on); docx2pdf/MS Word COM when Word is installed for maximum Word->PDF fidelity. AVOID: pdf2docx (requires PyMuPDF AGPL), PyMuPDF/pymupdf4llm, Ghostscript backends (AGPL), Surya OCR (GPL plus model restrictions), Marker (GPL) and any cloud OCR backend. Why: this combination covers Acrobat's 'Export PDF' and 'Create PDF from Office' with only MIT/BSD/Apache/MPL code. The one acknowledged gap is PDF->DOCX fidelity, which should be a roadmap item (or a paid SDK option) rather than a reason to accept AGPL. |

### Campos incertos (omitidos)

- accuracy_benchmark
- api_maturity
- business_model_reference
- compare_capability
- cost
- license_scope
- model_footprint
- offline_privacy
- packaging_footprint
- security_posture
- windows_support

---

## 14 Local LLM + RAG stack: llama.cpp (llama-server / llama-cpp-python) or Ollama or Microsoft Foundry Local; models Qwen3/Qwen3.5, Phi-4(-mini), Gemma 3/Gemma 4; vector store sqlite-vec or LanceDB

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Local LLM + RAG stack: llama.cpp (llama-server / llama-cpp-python) or Ollama or Microsoft Foundry Local; models Qwen3/Qwen3.5, Phi-4(-mini), Gemma 3/Gemma 4; vector store sqlite-vec or LanceDB |
| **category** | Local AI platform (inference runtime + models + embeddings + vector DB) for summarize / ask-the-document / translate |
| **maintainer** | llama.cpp: ggml-org (Georgi Gerganov, ggml.ai, plus a large community). llama-cpp-python: Andrei Betlen (abetlen). Ollama: Ollama Inc. Foundry Local: Microsoft. Qwen: Alibaba Qwen team. Phi: Microsoft Research. Gemma: Google DeepMind. sqlite-vec: Alex Garcia (asg017; Mozilla Builders sponsored). LanceDB: LanceDB Inc. |
| **latest_version** | llama.cpp build b11860 (2026-10-24; rolling builds several times a day). llama-cpp-python 0.3.36 (2026-10-01). Ollama v0.40.11 (2026-10-24); ollama-python 0.6.3 (2026-09-29). Foundry Local SDK 2.2.1 (2026-10-21/23); CLI preview 0.12.1 (2026-10-23); GA announced in spring 2026 (Microsoft lists it as GA in its Apr-2026 'What's new'). Models: Qwen3 (Apr-2025) and Qwen3-2507 refresh (Aug-2025); Qwen3.5 small dense 0.8B/2B/4B/9B plus 27B/35B-A3B (Feb-2026); Qwen3.6 27B/35B-A3B; Qwen3.8-27B (Aug-2026). Phi-4-mini-instruct (Feb-2025), Phi-4-mini-flash-reasoning (Jun-2025), Phi-4-reasoning-vision-15B (Jan-2026). Gemma 3 (Mar-2025); Gemma 4 E2B/E4B/12B/26B-A4B MoE/31B (released 2026-04-02; QAT Q4_0 GGUF Jun-2026). sqlite-vec stable 0.1.9 (2026-03-31) with 0.1.10-alpha.4 (2026-05-18). LanceDB Python 0.40.0 (2026-10-07), 0.41 betas in Oct-2026. |
| **activity** | llama.cpp: extremely active (~132k stars, multiple builds per day, day-0 support for most new open models); no abandonment risk, but the API and CLI flags change often, so pin builds. Ollama: very active (~185k stars, near-daily releases); the company now also pushes paid cloud models. Foundry Local: active Microsoft product (SDK v2 rewrite in 2026, ~2.6k stars), subject to corporate strategy shifts. llama-cpp-python: lags llama.cpp with irregular releases (single maintainer, moderate risk). sqlite-vec: single maintainer, slow cadence (stable 0.1.9; ANN index work in 0.1.10 alphas since Mar-2026, no stable release yet), so moderate risk. LanceDB: VC-backed company, very frequent releases (0.41 betas weekly). Model families (Qwen, Gemma, Phi) refresh every 3-6 months. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | llama.cpp / ggml: MIT. llama-cpp-python: MIT. Ollama: MIT (server and ollama-python). Foundry Local: SDK MIT; CLI under proprietary Microsoft Software License Terms. sqlite-vec: MIT OR Apache-2.0. LanceDB: Apache-2.0. Model weights: Qwen3 / Qwen3.5 / Qwen3.6 / Qwen3.8-27B Apache-2.0 (but Qwen3.8-Flash-Next is 'other'); Phi-4 family MIT; Gemma 4 Apache-2.0; Gemma 3 and EmbeddingGemma 'Gemma Terms of Use' (source-available, not OSI). Embeddings: Qwen3-Embedding Apache-2.0; BAAI bge-m3 MIT; intfloat multilingual-e5 MIT. |
| **transitive_license_risk** | Low for the core. llama.cpp's optional CUDA backend requires shipping NVIDIA CUDA runtime DLLs (redistributable under the NVIDIA EULA, not open source); the Vulkan or CPU builds avoid this. Ollama bundles llama.cpp/ggml plus its own Go engine (MIT) and CUDA/ROCm libraries in its Windows installer. LanceDB pulls pyarrow (Apache-2.0) and lance (Apache-2.0). Document loaders often used in RAG tutorials, PyMuPDF / pymupdf4llm (AGPL) and unstructured[pdf] (which pulls pdfminer plus optional AGPL/GPL bits), must be avoided; use pypdfium2/pdfplumber for text. LangChain (MIT) and LlamaIndex (MIT) are permissive but heavy; not required. sentence-transformers is Apache-2.0, but pulls torch (BSD) at ~1 GB; prefer GGUF embeddings through llama.cpp or ONNX via onnxruntime. |
| **license_change_history** | Gemma moved from the restrictive Gemma Terms of Use (Gemma 1-3, EmbeddingGemma) to OSI Apache-2.0 with Gemma 4 (Apr-2026), which significantly lowers risk. Qwen moved to Apache-2.0 for almost all open checkpoints from Qwen2.5/Qwen3 onward (earlier Qwen 'Tongyi Qianwen' license had a 100M MAU clause). Some Qwen flagship or 'Flash' checkpoints remain non-Apache. Phi stays MIT. Ollama remains MIT but is adding commercial cloud features (opt-out possible). Foundry Local CLI terms are proprietary and may change at Microsoft's discretion. llama.cpp has been MIT since inception, so its risk is very low. |
| **can_be_sold** | Yes, with conditions. llama.cpp / llama-cpp-python, Ollama (as a bundled or required sidecar), sqlite-vec and LanceDB can be shipped in a commercial product with notices. Qwen3.x (Apache checkpoints), Phi-4 (MIT) and Gemma 4 (Apache-2.0) weights can be redistributed or downloaded on first run. Gemma 3 is allowed only with its use policy flowed down. The Foundry Local CLI cannot be bundled or redistributed; the Foundry Local SDK (MIT) is possible, but verify the native runtime terms and disable telemetry. |
| **cost** | Free (all runtimes, vector stores and recommended weights). Hidden costs are hardware (RAM/GPU on office PCs) and download bandwidth (2-6 GB per model). Ollama Cloud and Foundry (Azure) cloud tiers are paid and out of scope. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | render / annotate / page_ops / text_edit / forms / signatures / redaction: none (AI layer only). ocr: optional via multimodal models (Gemma 4 and Qwen3.5 vision-language variants, Phi-4-multimodal, Phi-4-reasoning-vision) through llama.cpp mtmd / llama-server image input, which is useful for OCR fallback or chart/table description but slower than a dedicated OCR. conversion: none. compare: semantic 'explain differences between versions' via LLM over two extracted texts (complements a deterministic diff). redaction: PII suggestions via LLM (NER-like prompting, JSON output) as a second opinion next to Presidio. Core AI functions: summarize (map-reduce over chunks for long PDFs), ask-the-document RAG with page-level citations, translate (PT<->EN/ES/FR etc.), structured extraction (dates, parties, amounts, NIF) via JSON-schema/grammar-constrained output (llama.cpp GBNF/JSON schema, Ollama 'format' JSON schema), classification and tagging. |
| **text_edit_depth** | Not applicable (does not edit PDF content); can propose rewritten text that the PDF editor layer applies. |
| **redaction_type** | Not applicable. The LLM only suggests candidate spans; actual removal must be done by the redaction engine, and suggestions must be human-reviewed (LLMs miss or hallucinate spans). |
| **compare_capability** | Semantic or narrative comparison only ('what changed in clause 5'), with no pixel or structural diff. Output can be exported as part of the comparison report. |
| **standards_compliance** | Not applicable to PDF standards. Relevant regulations: GDPR (local processing means no transfer and no processor contract needed for inference), EU AI Act transparency for AI-generated content, and ISO/IEC 42001 as optional governance. Ollama and llama-server expose OpenAI-compatible APIs (de-facto standard); Foundry Local is OpenAI-compatible as well (including Responses API format). |
| **pt_eid_integration** | Not applicable. |
| **language** | llama.cpp: C/C++ core; Python via llama-cpp-python (ctypes/CFFI wheels) or HTTP to llama-server. Ollama: Go server plus llama.cpp/ggml; clients in Python/JS (MIT). Foundry Local: C++ runtime with C ABI; SDKs for C#, Python, JS, Rust, C/C++. sqlite-vec: C SQLite extension (loadable in Python's sqlite3, also WASM). LanceDB: Rust core with Python/TypeScript/Rust SDKs. |
| **process_model** | Recommended: sidecar llama-server.exe (bundled, MIT) bound to 127.0.0.1 on a random port with an API key, managed by the Python backend (start/stop, health checks, model swap). Crashes or out-of-memory errors in the inference engine then cannot take down the PYDEF UI or backend. Alternative in-process: llama-cpp-python (GIL released during inference; one model instance per process, not thread-safe for concurrent requests). Ollama: separate service, either requiring the user to install it or silently installing it; it exposes localhost:11434 to all local apps, and older versions bound 0.0.0.0 in some setups, so ensure OLLAMA_HOST=127.0.0.1. Foundry Local SDK v2: in-process native runtime (~20 MB) with an optional local web server. sqlite-vec: in-process (SQLite extension, per-connection). LanceDB: in-process embedded (Rust via PyO3), file-based on disk, no server. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **limitations** | 1) Hardware variability: many office PCs have 8-16 GB RAM and no dGPU. Plan a 'lite' profile (Qwen3.5-2B/4B Q4 or Gemma 4 E2B/E4B) and a 'standard' profile (Qwen3.5-9B or Gemma 4 12B), and let users opt out. 2) CPU latency for long documents (minutes), so use background jobs, streaming output and incremental summaries. 3) Hallucinations: always ground answers with citations and refuse when no supporting chunk exists. 4) pt-PT versus pt-BR drift. 5) Model downloads of 2-6 GB need an offline-installable model pack for air-gapped offices. 6) llama-cpp-python lags llama.cpp, and Ollama and Foundry add installation or licensing friction. 7) sqlite-vec stable releases have brute-force KNN only (fine up to ~100k-1M chunks per user) and its ANN indexes are still alpha; LanceDB is heavier but scales and offers hybrid search. 8) Scanned PDFs need OCR before RAG. 9) EU AI Act and professional-secrecy contexts (lawyers, accountants) require clear AI disclaimers and audit logs. |
| **build_vs_buy_score** | Mostly build-on-OSS: medium effort (4-8 weeks for a solid v1 covering a model manager, llama-server sidecar, chunking with page/bbox mapping, sqlite-vec index, citations UI, summarize and translate flows, and a pt-PT prompt set). 'Buying' means cloud APIs (Azure OpenAI or Adobe AI Assistant), which contradicts the GDPR-local promise. Score: 4/10 effort (the components are mature; integration and UX are the work). |
| **pydef_role** | USE (primary runtime): bundled llama.cpp llama-server (MIT; Vulkan + CPU builds, optional CUDA download) as a localhost sidecar with an OpenAI-compatible API. It gives full control, no telemetry, day-0 model support and no third-party installation. OPTIONAL: Ollama as a 'bring your own runtime' if already installed (detect localhost:11434; enforce OLLAMA_NO_CLOUD=1), and Foundry Local SDK v2 (MIT) as an optional NPU-accelerated backend on Copilot+ PCs once its native runtime terms and telemetry are verified. Never bundle the Foundry Local CLI (license forbids combining it with your app for others). llama-cpp-python only if in-process is essential. MODELS: default Qwen3.5-4B (Apache-2.0) for summarize, Q&A and translate on typical PCs; Qwen3.5-9B or Gemma 4 12B (Apache-2.0) for the higher tier; Gemma 4 E2B/E4B or Qwen3.5-2B as the lite tier; Phi-4-mini (MIT) as an English-centric fallback. Avoid Gemma 3/EmbeddingGemma (Gemma Terms), Llama (community license caps) and any non-Apache Qwen checkpoints. EMBEDDINGS: Qwen3-Embedding-0.6B (Apache-2.0) or bge-m3 (MIT) served by llama-server --embedding. VECTOR STORE: sqlite-vec (MIT/Apache) as the default per-document or per-workspace index (single file, tiny, in-process, fits a desktop app), combined with SQLite FTS5 for keyword hybrid search. LanceDB (Apache-2.0) is the optional choice for large document libraries (100k+ chunks) or advanced hybrid search. Why: an all-permissive (MIT/Apache) stack that runs 100% offline on Windows. It delivers Acrobat AI Assistant-like features (summary, Q&A with citations, translation, PII suggestions) without cloud transfer, which is PYDEF's main GDPR selling point. |

### Campos incertos (omitidos)

- accuracy_benchmark
- ai_capabilities
- api_maturity
- business_model_reference
- inference_runtime
- language_support_pt
- license_obligations
- license_scope
- model_footprint
- offline_privacy
- packaging_footprint
- security_posture
- windows_support

---

## 15 Digital signature stack: pyHanko (+ pyhanko-certvalidator, python-pkcs11) + Cartão de Cidadão via PKCS#11 (Autenticação.gov middleware) + Chave Móvel Digital SCMD signing service (AMA) + Cloud Signature Consortium (CSC) remote signing + EU DSS (validation reference)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Digital signature stack: pyHanko (+ pyhanko-certvalidator, python-pkcs11) + Cartão de Cidadão via PKCS#11 (Autenticação.gov middleware) + Chave Móvel Digital SCMD signing service (AMA) + Cloud Signature Consortium (CSC) remote signing + EU DSS (validation reference) |
| **category** | Signature (PAdES signing, timestamping, validation against EU trusted lists; Portuguese eID integration) |
| **maintainer** | pyHanko / pyhanko-certvalidator / pyhanko-cli: Matthias Valvekens (core maintainer, Belgium; project site docs.pyhanko.eu). python-pkcs11: pyauth community. Autenticação.gov middleware (pteid-mw): AMA - Agência para a Modernização Administrativa (Portugal), GitHub amagovpt/autenticacao.gov. CMD signature service (SCMD): AMA, documented in amagovpt/doc-CMD-assinatura. CSC API: Cloud Signature Consortium (industry association; spec v2.x aligned with ETSI TS 119 432). EU DSS: European Commission (DIGIT, Digital Building Blocks), GitHub esig/dss. |
| **latest_version** | pyHanko 0.38.0 (2026-10-17); pyhanko-certvalidator 0.33.0 (2026-10-17); pyhanko-cli 0.6.0 (2026-10-17). python-pkcs11 0.10.1 (2026-10-20). Autenticação.gov middleware v3.16.0 (2026-09-14; v3.15.0 2026-04-16; v3.14.0 2025-07-02; 3.12+ supports the new Cartão de Cidadão issued since June 2024). doc-CMD-assinatura last updated 2026-04-27. EU DSS 6.5.1 (2026-10-14; 6.5 on 2026-08-28). CSC API spec v2.x (v2.0.0.2 published 2023); pyHanko's CSCSigner implements CSC API v1.0.4.0. |
| **activity** | pyHanko: very active (2025: 0.27.0-0.32.0; 2026: 0.33.0, 0.34.x, 0.35.x, 0.36.x, 0.37.0, 0.38.0, roughly monthly), only 6 open issues, CI with real signing hardware (since 0.33.0). Its bus factor of 1 is the main risk; mitigated by MIT license, high code quality and EU adoption. python-pkcs11: revived, with frequent releases in 2026. Autenticação.gov middleware: official government project, ~2 releases per year. EU DSS: EC-funded, releases ~2-3 per year with RCs (6.5.RC1 Jul-2026, 6.5 Aug-2026, 6.5.1 Oct-2026); no abandonment risk. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license_scope** | Code only; no models. The CMD signing service is a government online service, governed by an AMA protocol (adhesion agreement) and certification of the integrating application rather than a software license. The ApplicationId is issued only after formal protocol and certification. Remote QTSP (CSC) services are governed by each provider's commercial contract. The Cartão de Cidadão middleware is installed by the end user (official AMA installer); PYDEF only loads its PKCS#11 DLL at runtime and does not redistribute it. |
| **license_obligations** | MIT: include notices for pyHanko, certvalidator, python-pkcs11, asn1crypto, oscrypto, aiohttp (Apache-2.0), lxml (BSD), and others. EUPL-1.2 (middleware): no obligation if PYDEF merely dynamically loads the user-installed pteidpkcs11.dll through the standard PKCS#11 interface. If you redistribute or modify the middleware, EUPL copyleft applies (EUPL is compatible with GPL/LGPL/MPL). LGPL-2.1 (EU DSS): if bundled as a Java sidecar, ship unmodified DSS jars as replaceable files, include the LGPL text and a source offer or link, and allow relinking; your own code is unaffected when it talks to DSS via REST. CMD protocol obligations: follow AMA integration guidelines (UI flow, logos only after consultation, encryption of phone number/PIN/OTP with the AMA certificate) and pass AMA certification (compliance report signed with LTV, demo video, 5 signed samples from pre-production, integration source code). |
| **license_change_history** | pyHanko: MIT since inception; the 0.29.0 split into namespace packages (pyhanko core vs pyhanko-cli) did not change the license. EU DSS: LGPL-2.1 historically, with no change; DSS 6.x moved to the jakarta namespace (javax users stay on 5.13.x). Autenticação.gov: EUPL (1.1 to 1.2). Risk of future change: low for all. |
| **can_be_sold** | Yes. pyHanko and python-pkcs11 (MIT) can be embedded in a commercial product. Cartão de Cidadão signing via the user-installed middleware is allowed with no license fee. EU DSS (LGPL-2.1) is fine as a separate sidecar or for reference testing. CMD signing is allowed only after AMA protocol and certification of PYDEF as an integrating application. CSC remote signing requires a contract with a QTSP. |
| **business_model_reference** | Competitor reference: Adobe Acrobat signs with Cartão de Cidadão via Windows CSP/PKCS#11 and validates using the Adobe Approved Trust List (AATL) and the EUTL; Adobe Sign/Acrobat Sign offers cloud QES via CSC-compliant QTSPs (paid). Portuguese market: the free Autenticação.gov app signs PDFs with CC/CMD (PAdES, visible signature, timestamp), and commercial products (e.g. Multicert, DigitalSign, DocuSign with PT QTSPs) sell remote qualified signatures. PYDEF can position as 'Acrobat-like editor plus native CC/CMD signing plus EU trusted-list validation' in one desktop tool. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | render / annotate / page_ops / text_edit / ocr / conversion / compare / redaction: none (pyHanko only performs the incremental updates needed for signing, form-field creation and stamps). forms: creates and fills signature fields (visible or invisible, appearance streams), field locks (FieldMDP), certification signatures (DocMDP), and basic form filling during signing. signatures: (1) PAdES baseline signing B-B, B-T (RFC 3161 timestamp), B-LT (embedding OCSP/CRL in the DSS dictionary) and B-LTA (document timestamps, chained), plus CAdES detached signatures; (2) signers: SimpleSigner (PKCS#12/PEM), PKCS11Signer (python-pkcs11, used for Cartão de Cidadão and HSMs), CSCSigner (CSC API v1.0.4.0 signHash, with batch control; OAuth2 and SAD supplied by the integrator), ExternalSigner and the interrupted/deferred signing API (for CMD SCMD: compute digest, call AMA, embed the CMS), async signers (e.g. AWS KMS example), and ML-DSA (post-quantum) via PKCS#11 since 0.36.0; (3) visual stamps with text, images, QR codes and OpenType fonts; (4) encrypted PDFs (RC4/AES, public-key encryption); (5) validation: integrity, coverage (incremental-update analysis, modification diff policy), certificate path validation with revocation (OCSP/CRL), timestamp validation, an AdES validation engine per ETSI EN 319 102-1 (the deprecated legacy LTV validation was removed in 0.35.0), and, since 0.30.0 (incubating), validation against ETSI TS 119 612 trusted lists with qualification judgments for signatures and timestamps; the LOTL anchor handling was realigned and pinning to a specific anchor added in 0.36.0. EU DSS adds: full ETSI validation reports (simple, detailed, diagnostic, ETSI TS 119 102-2 report), TL/LOTL download and caching, signing via REST, and XAdES/CAdES/JAdES/ASiC support. |
| **text_edit_depth** | Not applicable (signing uses incremental updates and never rewrites existing content, so prior signatures stay valid). |
| **redaction_type** | Not applicable. Note: true redaction must happen before signing; any later content-changing redaction invalidates signatures (pyHanko's difference analysis would flag it). |
| **compare_capability** | Structural only: pyHanko's modification analysis (DiffPolicy) classifies changes made after a signature (form filling, annotations, further signatures, or disallowed changes) for the validation report. There is no visual or text diff. |
| **ai_capabilities** | None. |
| **standards_compliance** | Generation: PAdES baseline profiles per ETSI EN 319 142-1 (B-B, B-T, B-LT, B-LTA); CMS/CAdES (RFC 5652, ETSI EN 319 122); RFC 3161 timestamps; PDF signatures per ISO 32000-1/ISO 32000-2 (PDF 2.0 features such as document timestamps and DSS/VRI); the Brazilian PAdES variant (0.38.0). Validation: AdES validation per ETSI EN 319 102-1; trusted lists per ETSI TS 119 612 (incubating, not exposed in the CLI); eIDAS (EU 910/2014 as amended by eIDAS 2.0, EU 2024/1183) qualification status of signatures and timestamps (QES/AdES-QC) derived from the EUTL. PDF/A: signing via incremental update preserves PDF/A conformance if appearance streams and fonts comply (PYDEF should verify with veraPDF). EU DSS is the EC reference implementation for eIDAS validation and conformance testing, and should be used as the oracle in PYDEF's test suite. |
| **language_support_pt** | Not language-dependent. Visible signature stamps support Unicode via OpenType fonts (pyHanko[opentype]), so Portuguese accents render correctly when a TTF/OTF font is embedded. PYDEF must localize the validation report UI and stamp texts ('Assinado digitalmente por', date and time in Europe/Lisbon) itself. |
| **language** | pyHanko: pure Python (>=3.10 since 0.34.0; Python 3.14 supported since 0.32.0), with sync and async APIs (aiohttp default fetcher since 0.37.0) and a separate CLI package. python-pkcs11: Python with a Cython extension. Autenticação.gov SDK: C/C++, Java, C# bindings (no official Python SDK; use PKCS#11 instead). CMD SCMD: SOAP/WSDL, callable from Python via zeep (MIT) or raw HTTP. EU DSS: Java (runtime Java 8+, tested up to Java 26), with REST/SOAP webservice modules. |
| **api_maturity** | pyHanko: high-quality, well-documented library API (docs.pyhanko.eu) and a reference implementation for PAdES in Python. It is pre-1.0 with regular breaking changes (0.29 namespace split, 0.31 config refactor, 0.35 removed legacy LTV validation, 0.37 removed deprecated APIs and reshuffled HTTPTimeStamper), so pin versions and budget for upgrades. Trusted-list and qualification support is marked incubating. python-pkcs11: stable, Pythonic. CMD SCMD: SOAP API documented in Portuguese (PDF specification plus WSDL), stable for years, but with a bureaucratic onboarding. EU DSS: very mature, extensive cookbook documentation, versioned REST API; heavy Java dependency. |
| **process_model** | pyHanko: in-process in the Python backend (async-friendly; PKCS#11 sessions should be used from one thread at a time). Cartão de Cidadão: in-process PKCS#11 DLL loaded via python-pkcs11. Isolating it in a small signing helper process is recommended so middleware crashes or PIN dialogs don't block the backend; use a single session per card. CMD and CSC: outbound HTTPS calls from the backend. EU DSS: sidecar (Spring Boot dss-demonstrations webapp or a minimal REST service) on localhost, started on demand only for 'advanced validation report'. Optionally use the EC-hosted demo for testing only, never for production document data (GDPR). |
| **model_footprint** | Not applicable (no AI or OCR models). |
| **inference_runtime** | Not applicable. |
| **offline_privacy** | Signing with Cartão de Cidadão is local, apart from optional timestamping and OCSP/CRL fetching for B-T/B-LT/B-LTA, which sends only hashes or certificate serials to the TSA/OCSP servers, not document content. CMD signing sends only the document hash (not the document) plus the encrypted phone number and PIN to AMA. CSC remote signing sends hashes to the QTSP. pyHanko and DSS have no telemetry. Validation needs online access to fetch TLs, OCSP and CRLs unless they are cached or embedded (LTV). GDPR: document content never leaves the PC; disclose AMA/QTSP/TSA as recipients of hashes and identity data. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **build_vs_buy_score** | Mostly integrate OSS: CC signing with pyHanko + PKCS#11 is low effort (1-2 weeks including visible-stamp UI). CMD integration is medium (2-4 weeks of development plus AMA certification lead time). CSC is medium (OAuth2 flows per QTSP). Validation UI with EUTL is medium-high (3-6 weeks; use pyHanko AdES engine plus DSS as the oracle). Buying alternatives (e.g. commercial signing SDKs such as Apryse, iText 'pdfHTML/sign' (AGPL/commercial), or Ascertia) are unnecessary. Score: 4/10 effort. |
| **pydef_role** | USE (core): pyHanko (MIT) as the signing and validation engine: PAdES B-B/B-T/B-LT/B-LTA, visible stamps, certification signatures, timestamping and AdES validation, plus trusted-list qualification checks once stable. USE: Cartão de Cidadão via python-pkcs11 plus the user-installed Autenticação.gov PKCS#11 module (EUPL, not redistributed) as the primary qualified-signature path (it matches what Portuguese offices already use). USE (phase 2): CMD signing via the AMA SCMD SOAP service plus pyHanko's interrupted signing API, after an AMA protocol and certification (a strong differentiator because no card reader is needed). OPTIONAL: CSC remote signing via pyHanko's CSCSigner for QTSP customers (Multicert/DigitalSign/other EU QTSPs), and the free Cartão de Cidadão TSA as the default timestamp service, configurable to a qualified commercial TSA. REFERENCE / OPTIONAL SIDECAR: EU DSS (LGPL-2.1, Java) for CI conformance testing and as an optional 'advanced validation report' add-on, kept out of the core installer to avoid shipping a JRE. AVOID: iText 7/8 (AGPL/commercial), PyMuPDF-based signing helpers (AGPL), and bundling or modifying the AMA middleware. Why: this delivers Acrobat-equivalent (or better for Portugal) eIDAS signing and validation with only MIT plus an optional LGPL sidecar, fully sellable, with native Portuguese eID support that Acrobat handles only generically. |

### Campos incertos (omitidos)

- accuracy_benchmark
- cost
- license
- limitations
- packaging_footprint
- pt_eid_integration
- security_posture
- transitive_license_risk
- windows_support

---

## 16 Redaction and comparison stack: Presidio (PII detection, PT recognizers to be added) + compare-pdf (Node visual diff, as reference) + PDF4QT Diff / PdfTool (C++/Qt compare and redaction reference)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Redaction and comparison stack: Presidio (PII detection, PT recognizers to be added) + compare-pdf (Node visual diff, as reference) + PDF4QT Diff / PdfTool (C++/Qt compare and redaction reference) |
| **category** | Redaction / comparison (PII suggestion, true removal, version differences) |
| **maintainer** | Presidio: Data Privacy Stack. Presidio was transferred in 2026 from Microsoft to an independent, community-governed GitHub org (data-privacy-stack/presidio) with a Technical Steering Committee; Microsoft supported the transition. compare-pdf: Marc Dacanay (marcdacz), single maintainer. PDF4QT: Jakub Melka (JakubMelka), single main author. |
| **latest_version** | presidio-analyzer and presidio-anonymizer 2.2.364 (2026-07-22); presidio-image-redactor 0.0.60 (2026-07-22). Earlier 2026 releases: 2.2.361 (Feb), 2.2.362 (Mar, HuggingFaceNerRecognizer and GPU control), 2.2.363 (Jun, German DE_* recognizers). compare-pdf (npm) 1.1.10, with the last commit in Jul-2026. PDF4QT v1.6.0.0 (2026-06-14); earlier v1.5.3.1 (2026-01-22), v1.5.2.0 (2025-09-20, redaction annotation support in PdfTool) and v1.5.1.0 (2025-04-27, license changed to MIT). |
| **activity** | Presidio: active (~11.5k stars; releases every 1-3 months; dependency pinning for supply-chain safety). Governance changed in 2026 from Microsoft to community; the long-term funding model is a medium uncertainty, but the MIT code and broad adoption reduce risk. compare-pdf: low activity (65 stars, ~73 commits, few releases), a niche test-automation tool with high bus-factor risk. PDF4QT: steadily active (~1.5k stars, 3-4 releases per year, commits in Oct-2026), but a one-person project (bus factor 1). |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | Presidio (analyzer, anonymizer, image-redactor, structured): MIT. compare-pdf: MIT. PDF4QT: MIT (since v1.5.1.0, 2025-04-27; previously LGPL-3.0). |
| **license_scope** | Presidio code is MIT, but the NLP models it loads have their own licenses. spaCy Portuguese pipelines (pt_core_news_sm/md/lg) are CC BY-SA 4.0 (attribution plus share-alike on the model). GLiNER PII models such as urchade/gliner_multi_pii-v1 and knowledgator/gliner-pii-base-v1.0 are Apache-2.0, while nvidia/gliner-PII is 'other'. lfcc/bert-portuguese-ner is MIT. Hugging Face transformers models vary. compare-pdf: MIT code; its GraphicsMagick engine invokes external GraphicsMagick/ImageMagick and Ghostscript binaries (Ghostscript AGPL-3.0 or Artifex commercial). PDF4QT: MIT code, linked against Qt 6 (LGPL-3.0, dynamic linking) and third-party libraries (OpenSSL Apache-2.0, LittleCMS MIT, OpenJPEG BSD-2, libjpeg IJG, FreeType FTL/GPL-2 dual (choose FTL), zlib, Blend2D zlib, Tesseract Apache-2.0, Leptonica BSD-2). |
| **license_obligations** | MIT: keep notices for Presidio, PDF4QT and compare-pdf. CC BY-SA 4.0 (spaCy pt models): attribution, plus share-alike if you distribute modified or fine-tuned model weights. Shipping the unmodified model is possible, but it adds legal ambiguity, so prefer Apache/MIT NER models (GLiNER multi-PII Apache-2.0, or a Portuguese BERT NER under MIT). Qt LGPL-3.0 (if shipping PDF4QT binaries or PdfTool): dynamic linking, user-replaceable Qt DLLs, LGPL text, Qt source availability offer, and no prohibition of reverse engineering for debugging Qt modifications in your EULA. FreeType: FTL requires a credit in documentation. Tesseract/Leptonica: Apache/BSD notices. |
| **transitive_license_risk** | compare-pdf: HIGH if using the default graphicsMagick engine, because PDF rasterization goes through Ghostscript (AGPL). Its 'native' engine uses pdfjs-dist (Apache-2.0) plus node-canvas (MIT, bundling cairo/pango LGPL/MPL) and pixelmatch (ISC), but requires shipping Node.js. Presidio: presidio-image-redactor pulls azure-ai-formrecognizer (MIT, cloud client), pydicom (MIT), python-gdcm (BSD-like), pytesseract (Apache-2.0) and opencv-python (Apache-2.0, the non-headless wheel bundles LGPL Qt/FFmpeg), so avoid image-redactor for PDFs. presidio-analyzer pulls spaCy (MIT) and phonenumbers (Apache-2.0). Common redaction tutorials use PyMuPDF (AGPL) 'apply_redactions()', which must be avoided. Other diff tools to avoid: diff-pdf (GPL-2.0) and DiffPDF (GPL-2.0). PDF4QT itself is now MIT and contains no AGPL/GPL code; it links Qt under LGPL. |
| **license_change_history** | PDF4QT: LGPL-3.0 to MIT on 2025-04-27 (issue #271), which allows copying or porting its diff and redaction algorithms into PYDEF with attribution. Presidio: license unchanged (MIT), but ownership moved from Microsoft to the community Data Privacy Stack org in 2026 (Docker images moved from MCR to ghcr.io). compare-pdf: MIT, unchanged. Future risk: low (MIT; a relicense would only affect new versions). |
| **can_be_sold** | Yes. Presidio (MIT) can be embedded; prefer Apache/MIT NER models over the CC BY-SA spaCy pt models or accept CC BY-SA attribution terms. PDF4QT (MIT) code can be reused or ported, and binaries can be shipped as a sidecar under Qt LGPL conditions. compare-pdf is sellable only with the native engine (no Ghostscript); because it requires Node.js, use it as a reference, not a dependency. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **text_edit_depth** | Not applicable to this stack. For redaction, PYDEF must edit content streams: remove text-showing operators or glyphs inside redaction rectangles, cut or mask image XObjects, and remove vector paths, all without PyMuPDF. |
| **compare_capability** | PDF4QT Diff: text and graphics differences page by page, visual highlighting, XML export of results. compare-pdf: visual pixel differences only (PNG diff images; pass/fail), no text or structural diff and no report beyond PNGs. Presidio: none. PYDEF target: (1) text diff via pdfplumber/pypdfium2 word extraction with Python difflib or diff-match-patch (Apache-2.0), mapped to bboxes; (2) visual diff via pypdfium2 rendering plus numpy/OpenCV or the pixelmatch Python port (ISC); (3) structural diff (pages added/removed/moved, annotations, form fields, metadata) via pikepdf; (4) an exportable HTML/PDF report with a side-by-side view, as Acrobat 'Compare Files' does. |
| **ai_capabilities** | Presidio provides entity extraction (PII) with NER models (spaCy, Stanza, Hugging Face transformers, GLiNER zero-shot) and is extensible with LLM-based recognizers. It is useful for redaction suggestions; human review remains required. PDF4QT and compare-pdf have no AI. The PYDEF local LLM can add semantic 'summary of changes' on top of deterministic diffs and act as a second-opinion PII detector. |
| **standards_compliance** | Redaction should follow ISO 32000-2 Redact annotations (mark, then apply) and NSA/NIST sanitization guidance (remove hidden data, metadata and incremental updates). Output can be re-saved as PDF/A-2b via pikepdf/veraPDF validation after redaction. Diff tools have no standard; Acrobat-style reports are a de-facto expectation. GDPR art. 5(1)(c) (data minimisation) and art. 25 justify true redaction. Presidio is not certified for any compliance; its docs warn it cannot guarantee finding all PII. |
| **pt_eid_integration** | Not applicable. Relevant PT identifiers to detect are listed under language_support_pt. |
| **language** | Presidio: Python (>=3.9/3.10), with REST Docker images and a structured-data module. compare-pdf: JavaScript/Node.js (npm). PDF4QT: C++20 with Qt 6 (6.9+ recommended); apps are Pdf4QtEditor, Pdf4QtViewer, Pdf4QtDiff, Pdf4QtPageMaster, Pdf4QtLaunchPad and the PdfTool CLI, plus a C++ library (pdf4qtcore) with installable API headers since 1.5.2.0. |
| **inference_runtime** | spaCy (thinc, CPU) or PyTorch/transformers or ONNX Runtime (GLiNER ONNX exports) for Presidio NER; PDF4QT uses Tesseract (C++) for OCR; compare-pdf runs on Node.js with pdf.js and canvas. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **limitations** | 1) Presidio lacks PT recognizers and pt-PT NER quality is moderate; custom work is required, and recall for names and addresses will never be 100% (human review UI mandatory). 2) Presidio operates on text: PYDEF must map character offsets back to PDF glyph bboxes (pdfplumber chars / pypdfium2 text page) and handle hyphenation, ligatures and broken ToUnicode maps; scanned PDFs need OCR with word boxes. 3) No permissive Python library performs true PDF redaction (the PyMuPDF option is AGPL), so PYDEF must build content-stream redaction with pikepdf or a rasterization fallback; this is the hardest part. 4) compare-pdf is a test utility (pixel diffs, Node, Ghostscript risk), not an end-user compare feature. 5) PDF4QT is C++/Qt and single-author; integrating it means a sidecar or porting code, and its diff report format (XML) needs conversion to a user-friendly report. 6) Visual diffs are sensitive to rendering or anti-aliasing noise and reflowed documents; text diffs are needed for reflowed versions. |
| **build_vs_buy_score** | PII suggestion with Presidio plus PT recognizers: low-medium effort (1-3 weeks). True redaction engine (content-stream glyph and image removal, sanitize, verify): high effort (1-3 months); the rasterize fallback takes days. Compare (text plus visual plus report): medium effort (3-6 weeks), using PDF4QT's MIT diff algorithm as a reference. Buying (Apryse, Draftable, iText pdfSweep commercial) is possible but costly and conflicts with the permissive-OSS goal. Overall score: 6/10 effort. |
| **pydef_role** | USE: Presidio analyzer plus anonymizer (MIT) as the PII suggestion engine, with a PYDEF-maintained 'PT pack' of recognizers (NIF/NIPC with mod-11, NISS, CC number with check digit, IBAN PT50, NIB, postal code, plates, PT phone via phonenumbers) and context words. Use GLiNER multi-PII (Apache-2.0) or a MIT Portuguese BERT NER for names and addresses (avoid relying on the CC BY-SA spaCy pt models, or accept attribution). Run it 100% locally and show suggestions for human approval in the UI. Contributing the PT recognizers upstream to Presidio is a goodwill and marketing opportunity. BUILD: a true-redaction engine on pikepdf (MPL-2.0) plus pypdfium2 (removal of text, images and vectors under boxes, full rewrite, metadata/JS/attachment/hidden-layer sanitization, post-verification by re-extraction), with a rasterize-and-OCR fallback for complex pages. REFERENCE / OPTIONAL: PDF4QT (MIT since Apr-2025) as the reference implementation for diff (page-by-page text and graphics compare, XML export) and redaction ('create redacted document'); port its algorithms into Python, or invoke PdfTool.exe as an optional sidecar for power users (respect Qt LGPL if shipping binaries). REFERENCE ONLY / AVOID as a dependency: compare-pdf (Node plus GraphicsMagick/Ghostscript AGPL risk). Re-implement its useful ideas (masks for dynamic areas, alt colors for added vs removed content, base64 fast-path) in Python with pypdfium2 rendering plus numpy/pixelmatch. AVOID: PyMuPDF apply_redactions (AGPL), diff-pdf/DiffPDF (GPL), Ghostscript, and Presidio image-redactor's Azure path. Why: this combination delivers Acrobat-class 'Redact plus Sanitize' and 'Compare Files', with a Portugal-specific PII advantage, using only MIT/MPL/Apache code. |

### Campos incertos (omitidos)

- accuracy_benchmark
- api_maturity
- business_model_reference
- capabilities
- cost
- language_support_pt
- model_footprint
- offline_privacy
- packaging_footprint
- process_model
- redaction_type
- security_posture
- windows_support

---

## 17 Desktop shell options: Tauri 2 / PyTauri / Electron / pywebview + Windows packaging (PyInstaller, Nuitka, NSIS/MSI/MSIX) and code signing (Azure Artifact Signing)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Desktop shell options: Tauri 2 / PyTauri / Electron / pywebview + Windows packaging (PyInstaller, Nuitka, NSIS/MSI/MSIX) and code signing (Azure Artifact Signing) |
| **category** | platform (desktop shell, packaging, code signing) |
| **maintainer** | Tauri: Tauri Programme within the Commons Conservancy (tauri-apps, board elections held 2026). PyTauri: community project (github.com/pytauri/pytauri, lead maintainer WSH032). Electron: OpenJS Foundation. pywebview: Roman Sirokov (r0x0r) + contributors, OpenCollective-funded. PyInstaller: PyInstaller dev team. Nuitka: Kay Hayen / Nuitka (commercial 'Nuitka Commercial' add-ons). Azure Artifact Signing (formerly Trusted Signing): Microsoft. |
| **latest_version** | Tauri core crate v2.12.5 (21 Oct 2026; 2.11.0 shipped 30 Apr 2026, 2.10.0 Feb 2026) with v3.0.0-alpha.5 in parallel (14 Oct 2026). PyTauri v0.8.0 (1-2 Sep 2025; no newer tagged release found as of Oct 2026, repo pushes continued to Dec 2025+). Electron 44.x stable (44.4.5 around 23 Sep 2026, Chromium ~150-152; 8-week major cadence). pywebview 6.2.1 (Apr 2026; 6.0 Aug/Sep 2025, 6.1 Dec 2025). Azure Trusted Signing rebranded as Azure Artifact Signing in 2026 (MS Learn page dated 29 Aug 2026). |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | Tauri: MIT OR Apache-2.0. PyTauri: Apache-2.0 (per repo; some crates dual MIT/Apache-2.0). Electron: MIT (bundles Chromium BSD-3-Clause + many third-party licenses, FFmpeg LGPL build). pywebview: BSD-3-Clause. PyInstaller: GPL-2.0-or-later with bootloader exception (output may be distributed under any license). Nuitka: Apache-2.0 (runtime/compiled output unrestricted). WebView2 runtime: Microsoft proprietary, redistributable under WebView2 runtime distribution terms. |
| **license_scope** | Framework code is permissive in all four shells. Runtime terms: WebView2 Evergreen/Fixed Version runtime is Microsoft-licensed and freely redistributable with the app (bootstrapper/offline installer). Electron ships Chromium + Node with a long LICENSES.chromium.html that must be shipped. PyInstaller's GPL applies to PyInstaller itself only; the bootloader exception explicitly permits proprietary bundled apps. Nuitka's compiled output is not encumbered (Nuitka Commercial is an optional paid add-on for code obfuscation/data-file protection). Azure Artifact Signing is a paid Azure service governed by Azure terms; certificates are short-lived (3 days) and Microsoft-issued. |
| **license_obligations** | Include MIT/Apache NOTICE texts for Tauri/Rust crates (cargo-about or cargo-license can generate a third-party notice file), Python package licenses for anything bundled by PyInstaller/Nuitka (Python itself PSF license; Qt not used in these stacks). Electron: ship Chromium/Node license files. If any LGPL native library is bundled (e.g. via PyInstaller), keep it as a separate replaceable DLL. No user/revenue caps in any of these shells. Azure Artifact Signing: identity validation of the legal organization (EU organizations eligible; individuals only US/Canada). |
| **transitive_license_risk** | Shells themselves are clean. Risk comes from what the Python sidecar bundles: PyInstaller/Nuitka will happily freeze PyMuPDF (AGPL), Ghostscript (AGPL) or pdftk (GPL) into the installer - the packaging step must be audited with a license scanner (pip-licenses, cargo-deny, license-checker for npm). Electron's FFmpeg is LGPL (dynamically linked, compliant by default). Some Tauri plugins and npm UI libraries carry their own licenses - audit npm tree too. |
| **license_change_history** | No license changes in Tauri (MIT/Apache since inception), Electron (MIT), pywebview (BSD) or Nuitka (Apache-2.0 since 2012). Main change in the period is commercial/branding: Microsoft Trusted Signing renamed Azure Artifact Signing (2026), and EV certificates lost their instant SmartScreen bypass (2024). Low risk of future license change for Tauri/Electron given foundation governance. |
| **can_be_sold** | Yes - all shells and packagers can be used in a closed-source commercial product, with conditions limited to notice/attribution files and auditing the frozen Python dependencies for AGPL/GPL. |
| **business_model_reference** | Not a competitor. Reference points: Stirling-PDF 2.x/3.x desktop app uses Tauri 2 + bundled JLink JRE (installer ~200+ MB). Digger Solo is a known PyTauri user. Most commercial PDF tools (Foxit, PDF-XChange) use native C++ shells; UPDF uses native/Qt per platform. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | Not a PDF engine. Shell capability matrix for PYDEF: Tauri 2 - native window + system WebView2, IPC commands, capability-based permission system, file associations ('Open with' .pdf), deep links, single-instance, auto-updater plugin (signed updates), dialog/fs/shell/notification plugins, sidecar binaries (run a frozen Python process), NSIS + MSI bundlers, ARM64 builds. PyTauri - Tauri with Python as the backend via PyO3 (in-process Python; FastAPI/Pydantic-style command API), pytauri-wheel lets you build without a Rust toolchain, standalone mode embeds a Python interpreter in the Tauri executable. Electron - bundled Chromium (consistent rendering, built-in PDFium viewer, printing to PDF), Node main process, electron-builder/Forge (NSIS, MSI, MSIX, Squirrel), mature auto-update; Python must run as a child process. pywebview - pure-Python wrapper over WebView2 (EdgeChromium) on Windows, JS<->Python bridge (js_api, window.state in v6), file dialogs, runs inside the Python process; packaged with PyInstaller/Nuitka/py2exe. Packaging: PyInstaller (onedir/onefile), Nuitka (standalone/onefile, compiled to C), Briefcase/MSIX optional. |
| **text_edit_depth** | Not applicable (shell layer). Text editing depth depends entirely on the PDF engine chosen (pypdfium2/pikepdf/etc.). |
| **redaction_type** | Not applicable (shell layer). |
| **compare_capability** | Not applicable (shell layer). |
| **standards_compliance** | Not applicable for PDF standards. Packaging standards: Authenticode signing (SignTool, RFC 3161 timestamps), MSIX packaging for Store/Intune, MSI (WiX v3 in Tauri) for GPO deployment in offices. |
| **pt_eid_integration** | Not provided by the shell. Important constraint: Cartão de Cidadão signing needs PKCS#11 middleware (Autenticação.gov) or the Windows certificate store, which must be reached from the native/Python side (Tauri Rust command or Python sidecar), not from the WebView JS sandbox. |
| **language_support_pt** | UI i18n is up to the web frontend (any i18n lib). WebView2 and Chromium spell-check support pt-PT dictionaries. NSIS and WiX installers support Portuguese installer languages. |
| **language** | Tauri: Rust core + any JS/TS frontend; bindings for Python via PyTauri (PyO3). Electron: JS/TS (Node) + C++. pywebview: Python (uses pythonnet/WebView2 on Windows). Packaging: PyInstaller (Python), Nuitka (Python->C). |
| **windows_support** | Tauri: Windows 10/11 x64 and ARM64 (native aarch64-pc-windows-msvc builds; NSIS installer runs under x86 emulation), Windows 7 possible with embedBootstrapper and windows7-compat feature. WebView2 preinstalled on Windows 10 (since April 2018 updates) and Windows 11. Electron 44: Windows 10+ x64/ARM64 (Windows 7/8 dropped since Electron 23). pywebview 6: Windows 10/11 with WebView2 + .NET Framework 4.6.2+ via pythonnet. PyInstaller/Nuitka: x64 and ARM64 Python builds. |
| **process_model** | Recommended for PYDEF: Tauri (Rust host + WebView2) + Python backend as a sidecar process (frozen with Nuitka standalone or PyInstaller onedir) talking over localhost HTTP (FastAPI/uvicorn bound to 127.0.0.1 with a random port + per-session token) or stdio JSON-RPC. This isolates PDF-parsing crashes (malicious PDFs) from the UI and avoids GIL issues. PyTauri runs Python in-process (PyO3), which is lighter but a native crash in a PDF lib takes down the whole app; GIL must be released for heavy work. pywebview: everything in one Python process; UI events on main thread, long jobs must use threads/processes. Electron: Node main + renderer processes + Python child process; heaviest. |
| **packaging_footprint** | Tauri shell alone: ~3-15 MB installer (typical 8-12 MB) because WebView2 is shared; WebView2 install modes: downloadBootstrapper (default, +0 MB, needs internet), embedBootstrapper (+~1.8 MB), offlineInstaller (+~127 MB), fixedVersion (+~180 MB). Electron: 80-250 MB installers, 200-300 MB RAM idle. pywebview + PyInstaller: ~25-40 MB for a minimal app. Python sidecar: CPython + FastAPI ~20-35 MB; adding pypdfium2 (~5-10 MB), pikepdf/qpdf (~10 MB), Pillow, ONNX Runtime CPU (~15-50 MB) and OCR models (10-200 MB) dominates - expect a 80-250 MB PYDEF installer driven by Python/AI, not by the shell. PyInstaller onefile extracts to %TEMP% at every start (3-10 s startup, AV heuristics); prefer onedir or Nuitka standalone. Nuitka: faster startup, compiled code harder to reverse, fewer AV false positives reported (anecdotal, e.g. 11/61 -> 1/60 detections), but long build times. MSIX optional for Store/Intune; NSIS per-user install avoids admin rights. |
| **model_footprint** | Not applicable (shell). RAM baseline: Tauri/WebView2 ~20-100 MB idle per window (WebView2 processes shared with Edge runtime); Electron ~100-300 MB idle; Python sidecar ~40-80 MB before loading PDF/AI libraries. |
| **inference_runtime** | None in the shell; whatever the Python sidecar ships (ONNX Runtime / OpenVINO / llama.cpp / Windows ML). |
| **offline_privacy** | All four shells run 100% locally with no telemetry by default (Tauri has no telemetry; Electron has none by default but Chromium crash reporter is opt-in; WebView2 runtime sends Microsoft diagnostic data per Windows settings - can be limited by enterprise policy). downloadBootstrapper needs internet at install; choose embedBootstrapper/offlineInstaller for air-gapped offices. Code signing services see only file hashes (Artifact Signing signs digests, binaries are not uploaded). |
| **accuracy_benchmark** | Not applicable. Size/memory comparisons available only from vendor or blog benchmarks (e.g. Tauri 8.6 MB vs Electron 244 MB installer; Tabularis 12 MB vs Beekeeper 201 MB on Windows) - no reproducible independent benchmark found. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | Tauri: security-audited (Radically Open Security audit for 2.0), capability/permission allowlists, CSP by default, isolation pattern; regular security advisories with quick patches. Electron: large attack surface; must enable contextIsolation/sandbox and update every 8 weeks to get Chromium security fixes. WebView2 Evergreen is auto-patched by Microsoft (advantage for Tauri/pywebview). pywebview: exposes Python functions to JS - must not load remote content. Main PYDEF risk is malicious PDFs parsed in the Python sidecar - process isolation + no shell exposure of localhost API (token, 127.0.0.1 only) recommended. SmartScreen: unsigned or newly signed binaries show 'Windows protected your PC' until reputation accumulates; EV no longer bypasses it (since 2024). |
| **build_vs_buy_score** | Low effort - use, do not build. Integrating Tauri + Python sidecar + signing pipeline is roughly 1-3 developer-weeks (CI with GitHub Actions, Nuitka build, signing, updater). No reason to buy anything except the code-signing service/certificate. |
| **pydef_role** | USE: Tauri 2 as the desktop shell (small installer, WebView2 shared runtime, MIT/Apache, mature updater, file associations, ARM64, audited security model; same choice made by Stirling-PDF desktop) with the Python PDF/AI backend as a separately frozen sidecar (Nuitka standalone preferred for startup and AV behaviour; PyInstaller onedir as fallback), communicating over 127.0.0.1 HTTP with a session token or stdio JSON-RPC. Ship NSIS per-user installer for small offices plus MSI for GPO/Intune; set webviewInstallMode to embedBootstrapper (or offlineInstaller for air-gapped clients). Sign every EXE/DLL (shell, sidecar, installer, updater artifacts) with Azure Artifact Signing (~US$10/month, requires the business to be a validated EU organization) and always with the same identity so SmartScreen reputation accumulates; consider MSIX via Microsoft Store for free signing and zero SmartScreen warnings. OPTIONAL: pywebview for a quick Python-only prototype/MVP (fastest path, BSD-3) and PyTauri if the team wants in-process Python and accepts 0.x risk. REFERENCE/AVOID: Electron - only if Chromium-exact rendering or Node ecosystem is mandatory; its 100-250 MB overhead and 8-week upgrade treadmill bring no benefit for PYDEF. Audit the frozen dependency tree to keep AGPL (PyMuPDF, Ghostscript) out of the installer. |

### Campos incertos (omitidos)

- activity
- ai_capabilities
- api_maturity
- cost
- limitations

---

## 18 Stirling-PDF (Stirling PDF 2.0, now 3.x) - open-core PDF editor/processor (web, desktop, server)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Stirling-PDF (Stirling PDF 2.0, now 3.x) - open-core PDF editor/processor (web, desktop, server) |
| **category** | competitor / reference architecture |
| **maintainer** | Stirling PDF Inc. (Stirling-Tools organization on GitHub; founded by Anthony Stirling, VC-backed company since 2024-2025) |
| **latest_version** | 3.2.2 (24 Oct 2026). Timeline: 2.0 released ~Dec 2025 (major redesign with Tauri desktop apps, text editor alpha, version history); 2.x line through 2.14.3 (6 Aug 2026); 3.0.0 (24 Sep 2026: PDF Processor, new text editor, free OAuth SSO); 3.1.0 (5 Oct 2026: Stirling Sign, Office Convert beta); 3.2.0 (15 Oct 2026: redesigned Page Editor). |
| **activity** | Extremely active: ~95k GitHub stars, ~11k forks, 6,400+ commits, weekly or faster releases, 340 open issues. Company-backed with paid team; reported 18M downloads and 53,000+ companies (vendor claim). Abandonment risk very low; the real risk is continued migration of features from MIT to proprietary directories. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | MIT for most of the repository (Copyright 2025 Stirling PDF Inc.), plus proprietary 'Stirling PDF User License' for app/proprietary/, app/saas/, engine/ (Python), frontend/src/editor/proprietary/, frontend/src/editor/desktop/, frontend/src/editor/saas/, frontend/src/editor/cloud/ and frontend/src/processor/. |
| **license_scope** | Code: mixed MIT + proprietary per directory. Notably the desktop editor frontend (frontend/src/editor/desktop), the processor UI and the Python 'engine' are proprietary, so the full desktop app is not purely MIT. Hosted AI and the stirling.com processor credits are a SaaS service under separate terms. Bundled third-party tools (LibreOffice MPL-2.0, Ghostscript AGPL, qpdf Apache-2.0, Tesseract Apache-2.0, Calibre GPL-3.0, ImageMagick) keep their own licenses. |
| **license_obligations** | MIT parts: keep copyright and permission notice. Proprietary parts: production use requires a paid Stirling PDF User License; trial/evaluation is internal only; modifications cannot be distributed; no selling or redistribution; notices must not be removed. Free plan described as free for individuals and small teams (originally up to 5 users in 2.0; 3.x pricing page lists Free with 1,000 monthly processor credits). |
| **transitive_license_risk** | High in the full/server build: Ghostscript (AGPL-3.0) used for compression/conversion, Calibre (GPL-3.0) for e-book conversion, LibreOffice (MPL-2.0, fine as separate process) - these are invoked as external processes (arms-length), which is how Stirling stays compliant, but copying the code that shells out still requires shipping those binaries under their licenses. Java stack is permissive (PDFBox Apache-2.0, BouncyCastle MIT-like, jpdfium/PDFium BSD/Apache). Frontend uses EmbedPDF (MIT, PDFium WASM), pdfjs-dist (Apache-2.0), @cantoo/pdf-lib (MIT). |
| **license_change_history** | Originally GPL-3.0 (2023), relicensed to MIT in 2024, then moved to open-core with proprietary 'proprietary/' folders (late 2024) and further proprietary directories in 2.0/3.x (desktop, saas, cloud, processor, engine). Trend is clearly toward more closed code - high risk that more features move out of MIT. |
| **can_be_sold** | With conditions: MIT-licensed directories can be forked and reused in a sold product (keep notices), but proprietary directories (desktop editor, processor, engine, SaaS) cannot be reused, and the Ghostscript/Calibre-dependent features must be avoided or replaced. The product itself cannot be resold as a whole. |
| **cost** | Free plan: US$0 (60+ tools, web/desktop/self-hosted, 1,000 monthly credits). Team: US$99/month with 100 users included (blocks of 100 users), adds SSO, team workspace, central tool catalog/editor deployment control. Enterprise: custom (air-gapped, SCIM, audit logs, data residency, SLA). PDF Processor/automation: US$0.01 per credit beyond allowance. Earlier models seen in 2025-2026: US$8-12 per user/month, or server licence US$99/month or US$1,000/year with unlimited users (2.0 launch). |
| **business_model_reference** | Open-core + usage-based SaaS: core PDF editor 'free and unlimited', monetization through (1) team/enterprise admin features (SSO for >5 users was paid until 3.0 made OAuth SSO free; SAML/SCIM/audit remain paid), (2) metered PDF Processor/API/AI credits (1,000 free per month, +500 if linked to stirling.com, then 1 cent per credit), (3) hosted AI and cloud editor, (4) enterprise air-gapped deployments. Pricing pivoted several times (per-seat -> flat server licence -> Team bundle of 100 users), signalling an experimental pricing strategy. Distribution via Docker (main channel), desktop installers (Windows/macOS/Linux) and browser cloud. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | render: yes (EmbedPDF/PDFium WASM viewer in React UI, dual-page/cover view, fit-to-width). annotate: yes (highlight, ink, arrows, polylines, sticky notes, stamps incl. QR; comment export to CSV). page_ops: yes (merge, split, rotate, reorder, crop, N-up, page numbers, redesigned Page Editor in 3.2). text_edit: yes (text editor alpha in 2.0, new text editor in 3.0, extra font support). forms: fill and basic create/flatten. signatures: draw/type/upload signatures, certificate signing (PKCS#12/PFX, JKS) via PDFBox+BouncyCastle, validate signature tool, Stirling Sign (3.1) workflow. ocr: yes (Tesseract/OCRmyPDF, server or full build). conversion: Office<->PDF via LibreOffice/'office-convert', HTML/URL/Markdown->PDF, PDF->images/Word/etc., Calibre e-books. compare: yes (text compare). redaction: manual area and auto (text/regex) redaction, sanitize (JS, metadata, embedded files). Other: compression (qpdf/Ghostscript), repair, watermark, encryption/permissions, PDF/A conversion, pipelines/no-code automation, REST API for nearly all tools, MCP server for agents, 40+ UI languages, undo/redo and version history. |
| **ai_capabilities** | Since 3.0: optional AI in the PDF Processor (classification, routing, extraction), Stirling Agent / AI chat over files, MCP endpoint for external agents. AI is off by default and can use local or self-hosted models, or Stirling-hosted AI when linked to stirling.com (consumes credits). No specific pt-PT features. |
| **pt_eid_integration** | None documented: no Cartão de Cidadão PKCS#11 middleware integration, no CMD/SCMD or CSC remote signing, no EU Trusted List validation. Signing relies on uploaded certificate files. |
| **language_support_pt** | UI translated into Portuguese (pt-PT and pt-BR locale files, community translations). OCR via Tesseract 'por' language pack (good for printed text). No NIF/IBAN entity detection. |
| **language** | Backend: Java 25 (default build), Spring Boot 4.1, PDFBox 3.0.8, BouncyCastle 1.85, jpdfium (PDFium JNI). Frontend: TypeScript, React 19, Mantine 8, EmbedPDF 2.15 (PDFium WASM), pdfjs-dist 5.4, @cantoo/pdf-lib. Desktop: Tauri 2 (Rust) shell. Proprietary 'engine': Python (uv-managed). External tools: LibreOffice, Tesseract/OCRmyPDF, qpdf, Ghostscript, Calibre, ImageMagick, WeasyPrint. |
| **windows_support** | Native Windows desktop installer (x64 and ARM64 packaged by third parties such as WAPT) built with Tauri 2 + WebView2; 'Open with' PDF file association. Desktop build bundles a JLink-trimmed JRE; Full-only tools (OCR, Office conversion) need a connected server or extra binaries. |
| **api_maturity** | REST API for almost all tools with OpenAPI/Swagger (springdoc), widely used in automation; frequent releases occasionally introduce regressions (e.g. 3.0.1 Windows desktop hotfix for double title bar and runaway temp log growth). Docs at docs.stirlingpdf.com reasonably complete. |
| **process_model** | Desktop: Tauri shell hosting the React UI + local Spring Boot backend (embedded JRE) as a sidecar process on localhost; external binaries invoked as subprocesses. Can also connect the desktop client to a remote Stirling server (hybrid mode). Server: Docker container (Ultra-Lite, Standard, Full/Fat variants). |
| **model_footprint** | AI is optional; local models are user-supplied (self-hosted LLM endpoint), so no bundled model footprint. Tesseract language data ~10-20 MB per language. |
| **accuracy_benchmark** | No published benchmarks for OCR or extraction accuracy; OCR quality equals Tesseract/OCRmyPDF. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | Recurring web-app vulnerabilities: CVE-2025-46568 (SSRF/arbitrary file read via WeasyPrint HTML conversion, fixed 0.45.0), CVE-2024-52286 (XSS via merge filenames), CVE-2026-41580 (stored XSS in get-info-on-pdf metadata, fixed 2.0.0), CVE-2026-57485 (backend API key exposure/privilege escalation, fixed 2.9.0). Further reported SSRF in URL-to-PDF and an RCE in <=2.13.2 appear in aggregators but could not be verified against NVD. Pattern: XSS/SSRF/access-control issues typical of a server product; fixes ship quickly. Desktop exposure lower but the local backend still parses untrusted PDFs. |
| **limitations** | For PYDEF: Java/JVM stack (heavy RAM and installer, not Python); key desktop editor code is proprietary; Full features depend on Ghostscript (AGPL) and Calibre (GPL) binaries; text editing still less robust than Acrobat; no Portuguese eID/CMD/PAdES-LTA; pricing and licensing change frequently; strong competitor already 'free for small teams', so PYDEF must differentiate (pt-PT eID signing, local AI, Windows-native UX, simpler licensing). |
| **build_vs_buy_score** | Medium: reusing MIT parts (React tool UIs, API design, pipeline concepts) can save months, but the desktop editor and AI engine cannot be reused; building an equivalent 60-tool suite from scratch is 12-24 developer-months. Buying Stirling (Team US$99/month) is cheap for internal office use but does not allow resale. |
| **pydef_role** | REFERENCE (and benchmark competitor), not a dependency. Validates PYDEF's architecture: web UI (React) in a Tauri 2 shell with a local backend sidecar and EmbedPDF/PDFium-WASM viewer - PYDEF can replicate this with a Python sidecar instead of a JVM. Useful to study: tool catalog (60+ tools), file-workspace UX with version history, REST/pipeline automation, MCP agent endpoint, credit-based AI monetization, open-core licensing split by directory. Borrowing MIT code is legally possible (keep notices) but should be limited to non-proprietary directories and audited per file to avoid copying from proprietary folders. Avoid its Ghostscript/Calibre-based features. As a competitor it is the main free alternative an office would compare PYDEF to: PYDEF should win on Portuguese eID/CMD/PAdES signing, pt-PT local AI, lighter footprint and native Windows integration. Offices can also use Stirling server in parallel for batch automation if desired. |

### Campos incertos (omitidos)

- compare_capability
- inference_runtime
- offline_privacy
- packaging_footprint
- redaction_type
- standards_compliance
- text_edit_depth

---

## 19 Desktop PDF competitors: PDF24 Creator, PDF-XChange Editor, PDFgear, UPDF, Foxit PDF Editor, Okular, BentoPDF

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Desktop PDF competitors: PDF24 Creator, PDF-XChange Editor, PDFgear, UPDF, Foxit PDF Editor, Okular, BentoPDF |
| **category** | competitor |
| **activity** | All actively maintained. PDF24: monthly releases for years. PDF-XChange: regular builds, major v11 in 2026. Foxit: two feature releases per year (2026.1, 2026.2) plus AI cadence. UPDF and PDFgear: aggressive release and marketing cadence (AI-centric). Okular: follows KDE Gear (3 releases/year). BentoPDF: very fast growth since late 2025 (16k stars), single main maintainer - bus-factor risk. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | PDF24 Creator: proprietary freeware (closed source). PDF-XChange Editor: proprietary (free viewer mode / paid Editor & Editor Plus / PRO). PDFgear: proprietary freeware. UPDF: proprietary (freemium). Foxit PDF Editor: proprietary (Foxit PDF Reader free). Okular: GPL-2.0-or-later (some parts LGPL), uses Poppler (GPL). BentoPDF: AGPL-3.0 dual-licensed with paid commercial license. |
| **license_scope** | Only Okular and BentoPDF publish source. Okular's code and its Poppler engine are GPL - copying code would force GPL on PYDEF. BentoPDF code is AGPL-3.0; additionally it loads AGPL components (PyMuPDF WASM, Ghostscript WASM, CoherentPDF) at runtime from CDN, and asks to retain its producer line in generated PDFs under the AGPL option. Commercial competitors' EULAs forbid reverse engineering/bundling; free tiers often restricted to personal use (e.g. PDF-XChange free mode watermarks paid features). |
| **license_obligations** | Not applicable for integration (competitors). If BentoPDF code were used: AGPL source disclosure for network users or buy the commercial licence (US$79 lifetime, unlimited devices/users, per official docs; US$49 promos seen) - and the commercial licence does not cover the AGPL third-party engines (PyMuPDF/Ghostscript remain AGPL from Artifex). Okular: GPL copyleft on any derivative. |
| **transitive_license_risk** | BentoPDF: highest - PyMuPDF (AGPL), Ghostscript (AGPL), CoherentPDF (AGPL) loaded from CDN; LibreOffice WASM (MPL-2.0). Okular: Poppler (GPL-2.0/3.0), KDE Frameworks (LGPL). Commercial products: not relevant (closed). |
| **license_change_history** | BentoPDF introduced its dual commercial licence in 2025 (AGPL from start). UPDF raised prices in March 2023 (US$39.99/yr, US$59.99 perpetual) and later (US$49.99/yr). Foxit moved to subscription-first with AI add-on and a perpetual 'Foxit PDF Editor 14' that excludes AI/cloud. PDF-XChange remains perpetual. No changes for PDF24 (always free) or Okular. |
| **can_be_sold** | Not applicable as integration targets: commercial products cannot be integrated; Okular code - no (GPL); BentoPDF - no (AGPL; avoid integration as instructed), only via its commercial licence, which still leaves AGPL third-party engines. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **language_support_pt** | UI in Portuguese: Foxit, PDF-XChange, UPDF, PDFgear, PDF24 (pt), Okular (pt-PT KDE translations), BentoPDF (multiple languages). OCR Portuguese supported in Foxit, PDF-XChange, UPDF, PDF24, BentoPDF (Tesseract 'por'). No NIF/IBAN/morada entity awareness in any. |
| **windows_support** | Windows-native: PDF24 (Windows only, Windows 7-11), PDF-XChange (Windows only, x64/ARM64), Foxit (Windows/macOS/mobile/web), UPDF (Windows/macOS/iOS/Android), PDFgear (Windows/macOS/iOS/Android/web). Okular: Windows via Microsoft Store/KDE builds (less polished, signing issues reported on Windows 11). BentoPDF: browser-based (self-host via Docker/static), no native Windows app. |
| **api_maturity** | Not applicable for integration. Automation: Foxit (admin console, Foxit PDF SDK separate product), PDF-XChange (command-line options, separate PDF-Tools and SDKs), PDF24 (command-line and 'PDF24 Toolbox' automation, MSI for enterprise deployment), BentoPDF (configurable web app, no stable API). |
| **process_model** | Native desktop processes (Foxit, PDF-XChange, PDF24, UPDF, PDFgear); cloud services for AI (UPDF, PDFgear, Foxit cloud AI) except Foxit Local AI and PDF-XChange BYOK. BentoPDF runs entirely in the browser via WASM workers. |
| **offline_privacy** | Fully local: PDF24 Creator desktop (files stay on PC), Okular, BentoPDF (browser-only processing), PDF-XChange core (AI only with user key). Foxit: local core, cloud AI by default, Local AI option in 2026.2, DMS/cloud features and telemetry configurable by admin. UPDF and PDFgear: AI features upload content to cloud services - GDPR concern for law/accounting offices; vendor ownership outside EU. PDF24 online tools upload to servers in Germany. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **limitations** | For PYDEF as competitive context: PDF24 is free and Windows-native - PYDEF cannot compete on price for basic tools, only on editing, eID signing and AI. PDF-XChange is cheap perpetual and very capable - strong benchmark for Windows office users. Foxit is the closest Acrobat substitute and now offers local AI - high bar on features. UPDF/PDFgear: good UX/AI but cloud AI and non-EU vendors raise GDPR doubts - privacy-first local AI is a PYDEF differentiator. Okular: weak on Windows, no editing. BentoPDF: AGPL - cannot be integrated (and its commercial licence does not clear its AGPL engines); web-only. None integrates CMD/SCMD or EU trust-list validation natively. |
| **build_vs_buy_score** | Not a build/buy component. Competitive gap analysis: matching PDF24/BentoPDF tool breadth is moderate effort (3-6 months on permissive libs); matching Foxit/PDF-XChange editing fidelity (reflow text editing, true redaction, PAdES LTV) is high effort (12+ months). |
| **pydef_role** | REFERENCE (competitive benchmarking) for all; AVOID integration of BentoPDF (AGPL + AGPL engines) and Okular (GPL). Use them to define the feature baseline and pricing: (1) PDF24 and PDFgear set the 'free' floor for page ops/conversion/OCR - PYDEF must include these at no extra cost; (2) PDF-XChange (~US$56-72 perpetual) and UPDF (~US$50/year or ~US$70-80 lifetime) set the price corridor for a small-office licence - suggests a perpetual or annual per-seat price around EUR 50-100; (3) Foxit (US$130-160/user/year + US$50 AI) is the feature ceiling below Adobe. Differentiators to pursue: native Portuguese eID (Cartao de Cidadao via PKCS#11, CMD/SCMD, CSC remote signing, TSA, EU Trusted List validation), PAdES B-LT/B-LTA, privacy-first local AI in pt-PT (summaries, Q&A with citations, NIF/IBAN/address redaction suggestions), GDPR-friendly EU vendor, and BYOK cloud AI like PDF-XChange as an optional mode. Copy UX ideas (PDF24 tool hub, PDF-XChange ribbon density, UPDF clean design) but no code. |

### Campos incertos (omitidos)

- accuracy_benchmark
- ai_capabilities
- business_model_reference
- capabilities
- compare_capability
- cost
- inference_runtime
- language
- latest_version
- maintainer
- model_footprint
- packaging_footprint
- pt_eid_integration
- redaction_type
- security_posture
- standards_compliance
- text_edit_depth

---

## 20 Adobe Acrobat Studio (plus Acrobat Standard/Pro) and commercial PDF SDKs: Apryse (ex-PDFTron) and Nutrient (ex-PSPDFKit)

### Informação básica

| Campo | Valor |
|---|---|
| **name** | Adobe Acrobat Studio (plus Acrobat Standard/Pro) and commercial PDF SDKs: Apryse (ex-PDFTron) and Nutrient (ex-PSPDFKit) |
| **category** | reference (target product to replace) + commercial SDK (buy-instead-of-build option) |
| **maintainer** | Adobe Inc. (Acrobat Studio / Pro / Standard). Apryse Software Corp. (Vancouver; formerly PDFTron, owned by Thoma Bravo; also owns iText, Xodo, LEADTOOLS, Qoppa). Nutrient (formerly PSPDFKit GmbH, Vienna; rebranded Oct 2024, backed by Insight Partners). |
| **activity** | All three are large, well-funded commercial vendors with quarterly (Apryse/Nutrient) or monthly (Adobe) releases; no abandonment risk. Risk is commercial: price increases (Adobe raised Acrobat Standard VIP prices from 1 Apr 2026), vendor consolidation (Apryse acquisitions), and licence-model changes toward usage/AI credits. |

### Licença e comercial

| Campo | Valor |
|---|---|
| **license** | All proprietary (LicenseRef-Proprietary). Adobe: Adobe General Terms of Use / VIP Terms. Apryse: Apryse Software License Agreement (commercial; trial key required). Nutrient: Nutrient Commercial License (quote-based). |
| **license_scope** | Acrobat: per named user subscription; desktop app + cloud services + generative AI (AI Assistant and PDF Spaces subject to Adobe Generative AI terms and usage limits). Apryse/Nutrient: licence covers SDK binaries per application/platform/feature module (e.g. Core, OCR, Office conversion, Digital Signatures, Redaction, Smart Data Extraction, AI modules); distribution rights for end-user desktop apps are priced per deployed seat/device or per app; server licences per server/CPU or document volume; Nutrient DWS Processor/Viewer API are usage-based cloud services. |
| **license_obligations** | Acrobat: cannot be embedded/redistributed - only usable as end-user tool. Apryse/Nutrient: production licence key embedded in app, annual renewal (or perpetual with maintenance for some Apryse deals), restrictions on number of end users/devices, domains (Web SDK) or servers, no exposing SDK as a general-purpose API to third parties, audit rights, attribution not required. Royalty/distribution fees for each copy of PYDEF sold would apply. |
| **license_change_history** | Adobe: launched Acrobat Studio Aug 2025 (Pro + AI Assistant + PDF Spaces + Express Premium), increased Acrobat Standard business prices from 1 Apr 2026, promotional upgrade path (up to 15% off Studio until 31 Oct 2026). PDFTron rebranded Apryse (Feb 2023); PSPDFKit rebranded Nutrient (Oct 2024) and moved to fully quote-based pricing with usage-based cloud APIs; Nutrient launched Python SDK in late 2025/early 2026. |
| **can_be_sold** | Acrobat: no (end-user tool only, the product PYDEF must replace). Apryse and Nutrient: yes with conditions - requires a commercial OEM/distribution licence whose cost scales with deployed users/devices and features; must renew annually to keep distributing. |
| **business_model_reference** | Adobe: per-user SaaS subscription with tiering (Standard -> Pro -> Studio, Studio ~25-36% more than Pro), AI bundled only in Studio (or as add-on), team/enterprise VIP contracts with 3-year commitment discounts, Reader free as funnel. For a 10-person Portuguese office: Acrobat Pro for teams ~US$2,900/year; Studio for teams ~US$3,600/year - this is PYDEF's value anchor ('Acrobat replacement saves EUR 2,500-3,500/year per 10 users'). Apryse/Nutrient: B2B developer licensing, annual contracts, modular feature pricing, minimum deals in the thousands to tens of thousands of USD per year - viable only if PYDEF revenue comfortably exceeds ~US$25-75k/year. |

### Funcionalidades e integração técnica

| Campo | Valor |
|---|---|
| **capabilities** | Acrobat Pro/Studio: render (reference quality), annotate (full), page_ops (full, organize, Bates, headers/footers), text_edit (paragraph reflow editing with font matching), forms (AcroForm creation with auto field detection, web forms, JavaScript), signatures (Adobe Acrobat Sign e-sign + certificate signing PAdES/LTV, AATL/EUTL validation), ocr (Adobe Paper Capture/editable scans), conversion (PDF<->Word/Excel/PowerPoint/images/HTML, high fidelity), compare (Compare Files with report), redaction (true redaction + Remove Hidden Information, search & pattern redaction), preflight (PDF/A/X/E/UA), accessibility checker, protect (encryption, certificate security), scan & optimize; Studio adds AI Assistant, PDF Spaces, generative content (Express). Apryse SDK: render, annotate (XFDF/Instant), page_ops, content editing (ContentReplacer, ElementBuilder; WebViewer content edit module with reflow), forms (create/fill/flatten, XFA partial), digital signatures (PAdES B-B..B-LTA, LTV, timestamps, HSM/PKCS#11 hooks, validation with trust lists), OCR module (Apryse/IRIS-based), Office conversion (native, no MS Office), compare (text and visual diff), redaction (true redaction), PDF/A conversion/validation, PDF/UA auto-tagging, Smart Data Extraction (tables, forms, reading order, AI). Nutrient SDK: render, annotate, page_ops, content editing (Web SDK content editor), forms, digital signatures (PAdES incl. LTV, validation), OCR (Nutrient OCR / Vision AdaptiveOcr), Office conversion, document comparison (text/visual), redaction (true + AI redaction), PDF/A, data extraction (Vision API), AI Assistant (chat, summarise, redact, translate, document editing agent). |
| **text_edit_depth** | Acrobat: content-stream replacement with paragraph reflow, auto font matching, handles subset fonts by substituting/system fonts with warning - gold standard. Apryse: low-level ContentReplacer/element editing plus WebViewer 'Content Edit' with paragraph reflow; subset fonts handled via font substitution/embedding. Nutrient: Web SDK content editor supports in-place paragraph editing with reflow inside text blocks; subset-font limitations documented (missing glyphs replaced with fallback font). |
| **redaction_type** | All three provide true redaction (content removal from content streams, images and annotations) with optional metadata/hidden-information sanitization (Acrobat 'Remove Hidden Information', Apryse Redactor + sanitize, Nutrient redaction + AI/pattern redaction). |
| **compare_capability** | Acrobat Pro: Compare Files - text, images, annotations, formatting differences, summary report export (PDF). Apryse: text diff and visual overlay comparison APIs, exportable result PDF. Nutrient: text and visual document comparison (Web SDK, Document Engine), exportable. |
| **ai_capabilities** | Acrobat Studio: AI Assistant (summaries, Q&A with clickable source citations, multi-document analysis up to ~100 files in PDF Spaces, AI agents/personas in Spaces, generate presentations/podcast-style audio overviews, translation), AI-powered PDF editing commands; cloud only, generative credit limits, Adobe states customer content is not used to train models. Apryse: Smart Data Extraction (layout, tables, key-value), AI-assisted auto-tagging, WebViewer AI integrations (BYO LLM samples). Nutrient: AI Assistant (chat over documents, summarisation, translation, AI redaction, document editing agent - Q1 2026), Vision API for extraction/classification; supports bring-your-own LLM including local/Azure OpenAI deployments. |
| **language** | Acrobat: native C++ app (Windows/macOS) + web/mobile. Apryse: C++ core with bindings for Python (apryse-sdk via private PyPI index), C#/.NET, Java, Node.js, Go, Ruby, PHP, C/C++, plus WebViewer (JS/WASM) and mobile SDKs. Nutrient: Web SDK (JS/WASM), Document Engine (server, Docker), .NET, Java, Python SDK (1.0, 2026), iOS/Android/React Native/Flutter/MAUI/Windows (UWP/WinUI) SDKs. |
| **api_maturity** | Apryse and Nutrient: very mature, extensive docs, samples and enterprise support SLAs; frequent but backward-compatible releases. Apryse Python requires private pip index and Python version range limits (3.5-3.12 documented). Nutrient Python SDK is new (1.0.x in 2026) - less battle-tested than its Java/.NET siblings. Acrobat exposes only limited automation (JavaScript, Action Wizard, legacy IAC/COM) - not an embeddable SDK (Adobe PDF Services API is separate, cloud). |
| **process_model** | Apryse/Nutrient: in-process native libraries (Python bindings via C API, thread-safe document locking), or WASM inside WebView2 (WebViewer / Nutrient Web SDK) - both fit a Tauri + Python architecture; Nutrient Document Engine runs as a separate server (Docker) - not ideal for desktop. Acrobat is a standalone app. |
| **accuracy_benchmark** | No public standard benchmark scores (OmniDocBench/olmOCR-Bench) published by Adobe, Apryse or Nutrient; vendors publish marketing comparisons only. Acrobat remains the de facto rendering/compatibility reference for PDF interoperability tests. |

### Riscos e recomendação

| Campo | Valor |
|---|---|
| **security_posture** | Acrobat/Reader: frequent CVEs (critical RCE/use-after-free) patched in monthly APSB bulletins; mature PSIRT; Protected Mode/sandbox. Apryse and Nutrient: fewer public CVEs, security-reviewed SDKs (SOC 2 for cloud services), quick patching via SDK updates; still parse untrusted PDFs in-process so sandboxing (sidecar) recommended. |
| **limitations** | Acrobat: subscription cost per user (~US$240-360/year), mandatory Adobe ID, cloud-centric AI with non-EU data processing, heavy install, vendor lock-in - the reason PYDEF exists. Apryse/Nutrient: opaque quote-only pricing with typical deals US$6.5k-220k/year, per-seat/device distribution fees that erode margins for a low-price office product, annual renewals (stop paying = stop shipping), licence-key management, Nutrient Python SDK still young, private PyPI for Apryse. Neither natively integrates Chave Movel Digital. |
| **build_vs_buy_score** | Buy (Apryse/Nutrient): fastest path to Acrobat-level fidelity (true redaction, reflow editing, PAdES-LTA, compare, Office conversion, PDF/A/UA) - saves an estimated 12-24 developer-months, but costs ~US$10k-75k+/year and scales with distributed seats; only justified if PYDEF targets >~200-500 paid seats or enterprise customers. Build on permissive stack (pypdfium2/PDFium BSD, pikepdf/qpdf MPL/Apache, pyHanko MIT for PAdES, EmbedPDF MIT viewer, Tesseract/PaddleOCR Apache): higher effort, especially reflow text editing and Office conversion, but zero per-copy cost. Recommended: build core, keep commercial SDKs as a fallback for hard features (text reflow editing, Office conversion) if a paying customer base justifies it. |
| **pydef_role** | REFERENCE: Acrobat Studio/Pro is the feature and price benchmark PYDEF must beat for a Portuguese office - target feature parity on the 80% daily tasks (view/annotate, organize pages, fill/sign forms with Cartao de Cidadao/CMD, OCR, convert, compress, true redaction, compare, PDF/A) plus pt-PT local AI (summaries and Q&A with citations, redaction suggestions for NIF/IBAN/addresses) without cloud upload; price well below Acrobat Pro for teams (US$288/user/year) - e.g. a perpetual or annual licence in the EUR 50-120 range. OPTIONAL (buy-instead-of-build): Apryse or Nutrient SDK only for specific gaps (WYSIWYG reflow text editing, high-fidelity Office<->PDF conversion, PDF/UA auto-tagging) if revenue supports a ~US$25k+/year contract; Nutrient Web SDK or Apryse WebViewer would slot into the Tauri WebView2 UI and their Python SDKs into the sidecar. Do not depend on them for the MVP: their per-seat distribution fees and annual renewals conflict with selling a low-cost office product, and the permissive open-source stack covers most needs. |

### Campos incertos (omitidos)

- cost
- inference_runtime
- language_support_pt
- latest_version
- model_footprint
- offline_privacy
- packaging_footprint
- pt_eid_integration
- standards_compliance
- transitive_license_risk
- windows_support
