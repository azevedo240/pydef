# PYDEF — Plano de implementação das fases 0 e 1

Data: 2026-10-24 · Desenho aprovado: abordagem A (Tauri 2 + interface React com EmbedPDF + motor Python local).
Relatório de referência: [PYDEF — Relatório do projeto](https://claude.ai/artifact/542DPwAo7DXNEGNxtP24QN) · pesquisa técnica em `pydef/report.md`.

**Objetivo das duas fases:** um PYDEF instalável no Windows que abre, mostra e guarda PDFs (fase 0) e que já substitui o Acrobat para comentar, organizar páginas, preencher formulários e assinar à mão (fase 1). A fase 1 termina no ponto de decisão A: *"já comentas e organizas páginas sem abrir o Acrobat?"*

---

## 1. Decisões de desenho que o plano assume

| Tema | Decisão | Porquê |
|---|---|---|
| Fonte da verdade do documento | O PDF aberto vive **em memória no EmbedPDF** (WASM). O motor Python recebe bytes e devolve bytes; nunca guarda estado entre pedidos. | Uma única cópia do documento; sem conflitos entre anotações feitas na interface e operações feitas em Python. |
| Anotações e comentários | Feitos na interface com o plugin de anotações do EmbedPDF, gravados como **anotações-padrão do PDF**. | Interoperam com o Acrobat e outros leitores. |
| Operações de páginas | Feitas em Python com **pikepdf** (juntar, dividir, rodar, reordenar, eliminar, extrair, inserir em branco). | pikepdf preserva marcadores, ligações e anotações; é a peça mais robusta (MPL-2.0). |
| Ciclo de uma operação Python | Interface exporta os bytes atuais (com anotações) → `POST` ao motor → recebe bytes novos → recarrega no visualizador, mantendo página e zoom. | Simples, sem estado partilhado. |
| Comunicação | HTTP em `127.0.0.1`, porta aleatória, **token de sessão** em cada pedido, CORS só para a origem do Tauri. | Nada fica exposto à rede; outro programa no PC não consegue usar o motor. |
| Empacotamento do motor | **Nuitka standalone (pasta)**, incluída como recurso do Tauri e lançada pelo Rust. | Arranque rápido; ficheiros MPL continuam substituíveis (sem "onefile"). |
| Vida do motor | O motor termina quando o *stdin* fecha (a app fechou ou rebentou). | Sem processos órfãos, sem depender de APIs do Windows. |
| Funcionamento offline | Fontes e WASM do EmbedPDF servidos localmente (sem CDN). | Requisito "os PDFs nunca saem do PC". |
| Versões fixadas | EmbedPDF **2.15.x (MIT)**, Tauri **2.12.x**, pypdfium2 **5.14**, pikepdf **10.17**, PyPDFForm **6.0**. | EmbedPDF v3 ainda é pré-lançamento. |

---

## 2. Estrutura do repositório

```
pydef/
├─ app/                      # Interface (Vite + React + TypeScript)
│  ├─ src/
│  │  ├─ viewer/             # Integração EmbedPDF (plugins, provider)
│  │  ├─ annotations/        # Barra de ferramentas, painel de comentários
│  │  ├─ pages/              # Miniaturas, organizar páginas
│  │  ├─ forms/              # Preenchimento de formulários
│  │  ├─ signature/          # Assinatura desenhada/escrita
│  │  ├─ engine/             # Cliente HTTP do motor (token, erros)
│  │  ├─ document/           # Estado do documento aberto, guardar, "alterações por guardar"
│  │  └─ i18n/pt-PT.json     # Textos da interface
│  └─ public/embedpdf/       # pdfium.wasm + fontes servidas localmente
├─ src-tauri/                # Shell Tauri 2 (Rust)
│  ├─ src/engine.rs          # Lançar/parar o motor, ler porta e token
│  ├─ src/main.rs
│  └─ tauri.conf.json
├─ engine/                   # Motor Python (uv, Python 3.12)
│  ├─ pydef_engine/
│  │  ├─ main.py             # Arranque: porta livre, token, handshake, watchdog stdin
│  │  ├─ api.py              # FastAPI: rotas
│  │  ├─ auth.py             # Verificação do token
│  │  ├─ pages.py            # Operações de páginas (pikepdf)
│  │  ├─ annotations.py      # Operações em lote (pypdfium2/pikepdf)
│  │  ├─ forms.py            # Formulários (PyPDFForm) — só se o EmbedPDF não chegar
│  │  └─ sandbox.py          # Corre cada operação num processo à parte
│  └─ tests/
│     ├─ fixtures/           # PDFs de teste (gerados + reais anonimizados)
│     └─ test_*.py
├─ scripts/
│  ├─ build-engine.ps1       # Nuitka → src-tauri/resources/engine/
│  └─ licenses.ps1           # Avisos de licença (pip-licenses + license-checker)
├─ docs/plans/
└─ .github/workflows/windows.yml
```

---

## 3. Fase 0 — Fundação

**Saída da fase:** instalador `.exe` que abre um PDF por diálogo ou arrastando, mostra-o com zoom, scroll, miniaturas e pesquisa, guarda, "guarda como" e imprime, tudo offline.

### 0.1 Projeto e ferramentas — S
- Criar `app/` com Vite + React + TypeScript; `src-tauri/` com `create-tauri-app` (Tauri 2.12).
- Criar `engine/` com `uv init`, Python 3.12, dependências: `fastapi`, `uvicorn`, `pypdfium2==5.14.*`, `pikepdf==10.17.*`.
- Ferramentas: pnpm, ESLint + Prettier, Ruff + mypy, Vitest, pytest.
- **Aceitação:** `pnpm tauri dev` abre uma janela vazia; `uv run pytest` corre (0 testes).

### 0.2 Motor Python mínimo — S
- `main.py`: escolhe porta livre em `127.0.0.1`, gera token (`secrets.token_urlsafe(32)`), escreve **uma linha JSON** no stdout `{"port":…,"token":…,"version":…}` e arranca o uvicorn.
- Watchdog: uma thread lê `sys.stdin`; ao receber EOF termina o processo.
- `auth.py`: dependência FastAPI que exige `Authorization: Bearer <token>` (comparação com `secrets.compare_digest`).
- CORS só para `http://tauri.localhost` (origem do Tauri 2 no Windows) e a origem do `vite dev`.
- Rotas: `GET /health` → `{"ok":true,"version":…}`; `POST /pdf/info` (bytes → nº de páginas, cifrado?, tem formulário?, tem assinaturas?).
- **Testes:** pedido sem token → 401; token errado → 401; `/pdf/info` com 3 PDFs de teste; stdin fechado → processo termina em < 2 s.

### 0.3 Ligar o motor ao Tauri — M
- `engine.rs`: no arranque, lança o executável do motor (em dev: `uv run python -m pydef_engine`; em produção: `resources/engine/pydef_engine.exe`) com stdin em *pipe*, lê a primeira linha do stdout, guarda porta e token no estado da app.
- Lançar com a flag `CREATE_NO_WINDOW` (`CommandExt::creation_flags(0x08000000)`) para não aparecer uma janela de consola; o motor continua a ser uma app de consola, para os *pipes* de stdin/stdout funcionarem.
- Comando Tauri `engine_info()` → `{baseUrl, token}` para a interface.
- Se o motor não responder em 10 s ou morrer: mostrar erro na interface com botão "Reiniciar motor".
- CSP do Tauri: `connect-src 'self' http://127.0.0.1:*`; sem `unsafe-eval`.
- **Aceitação:** a interface mostra "Motor ligado (versão X)" no rodapé; matar o processo do motor mostra o aviso e o botão reinicia-o.

### 0.4 Visualizador EmbedPDF — M
- **Spike primeiro (½ dia):** confirmar os nomes e APIs dos pacotes v2 (`@embedpdf/core`, `@embedpdf/engines`, plugins `loader`, `viewport`, `scroll`, `render`, `tiling`, `zoom`, `rotate`, `selection`, `search`, `thumbnail`, `annotation`, `history`, `export`, `print`) e como apontar o WASM e as fontes para ficheiros locais.
- Copiar `pdfium.wasm` e as fontes para `app/public/embedpdf/`; bloquear qualquer pedido externo (verificar no separador Rede das ferramentas de programador).
- Abrir PDF: diálogo do Tauri (`plugin-dialog`), arrastar e largar para a janela, e abrir com duplo clique (associação `.pdf` no instalador; o caminho chega como argumento).
- Ler o ficheiro com `plugin-fs` e passar os bytes ao EmbedPDF.
- Funções: zoom (ajustar à largura/página, +/−), scroll contínuo, miniaturas, pesquisa de texto, rodar a vista, PDFs com palavra-passe (pedir a palavra-passe).
- **Aceitação:** abre os PDFs de teste (incluindo um de 300+ páginas e um cifrado) sem bloquear a interface; nenhum pedido de rede.

### 0.5 Guardar, imprimir e estado do documento — S
- `document/`: guarda caminho, nome, "tem alterações por guardar".
- Guardar: `export` do EmbedPDF → bytes → escrever **primeiro num ficheiro temporário ao lado e depois renomear** (nunca deixa um PDF meio escrito).
- "Guardar como", imprimir (plugin `print`), aviso ao fechar com alterações por guardar, ficheiros recentes (lista local).
- Se o PDF tiver assinaturas digitais (`/pdf/info`), avisar antes de guardar que uma regravação completa as invalida; no spike 1.1 verificar se o EmbedPDF consegue guardar em modo incremental, que as preserva.
- **Aceitação:** guardar sem alterações produz um PDF que abre igual no Acrobat Reader; cortar a energia durante a escrita não corrompe o original (testado matando o processo).

### 0.6 Empacotamento, licenças e CI — M
- `build-engine.ps1`: `nuitka --standalone` → copia a pasta para `src-tauri/resources/engine/`; incluir no `tauri.conf.json` em `bundle.resources`.
- Instalador NSIS do Tauri, modo WebView2 *download bootstrapper* (instalador pequeno).
- `licenses.ps1`: gera `THIRD_PARTY_NOTICES.txt` (pip-licenses para Python, license-checker para npm) e **falha se encontrar AGPL/GPL**.
- GitHub Actions em `windows-latest`: lint, testes Python e TypeScript, build do instalador, verificação de licenças.
- Assinatura de código: **não** nesta fase (uso interno); fica para a fase 5.
- **Aceitação:** o instalador da CI instala num Windows limpo, abre um PDF sem Python instalado no PC, e desinstala sem deixar processos.

### 0.7 Segurança básica — S
- Cada operação do motor corre num **processo filho** (`sandbox.py`, `ProcessPoolExecutor` com 1–2 trabalhadores, tempo máximo 60 s); um PDF malicioso que rebente o PDFium não leva o motor consigo.
- Limite de tamanho de pedido (p. ex. 500 MB) e resposta de erro clara.
- **Testes:** PDF corrompido → erro 422 com mensagem, motor continua a responder.

---

## 4. Fase 1 — Comentários, páginas, formulários e assinatura desenhada

**Saída da fase:** usar o PYDEF durante um mês no escritório para comentar e organizar páginas sem abrir o Acrobat.

### 1.1 Spike: até onde vai o EmbedPDF nas anotações — S (1–2 dias)
Responder com um PDF de teste feito no Acrobat (com notas, destaques, caixas de texto, respostas e estados):
1. Lista e mostra **todas** as anotações já existentes, incluindo as de outros programas?
2. Edita texto, cor e posição de anotações existentes e apaga-as?
3. Lê e cria **respostas** (anotações com `IRT`, *in reply to*) e **estados** (`State`/`StateModel`: Aceite, Rejeitado, Concluído)?
4. Preserva autor (`T`), data (`M`) e assunto ao gravar?
5. Preenche formulários AcroForm pela interface (texto, caixas, rádio, listas) com acentos (ç, ã, õ)?

**Decisão:** o que o EmbedPDF não fizer, faz-se no motor Python com pypdfium2 (anotações) ou PyPDFForm (formulários), seguindo o ciclo "bytes → motor → bytes → recarregar". Registar o resultado em `docs/plans/spike-embedpdf.md`.

### 1.2 Barra de anotações — M
- Ferramentas: destacar, sublinhar, riscar, nota (post-it), caixa de texto, desenho à mão, retângulo, elipse, linha, seta, carimbos ("Aprovado", "Rascunho", "Confidencial", "Recebido" + data).
- Cor, espessura, opacidade e tamanho de letra; a última escolha fica memorizada por ferramenta.
- Atalhos de teclado (H destacar, N nota, T texto, Esc seleção).
- Anular/refazer com o plugin `history` (Ctrl+Z / Ctrl+Y).
- **Aceitação:** cada ferramenta cria uma anotação que, depois de guardada, aparece igual no Acrobat Reader.

### 1.3 Editar e eliminar — S
- Selecionar uma anotação: mover, redimensionar, mudar cor, editar texto, eliminar (tecla Delete ou menu).
- Funciona também em anotações criadas noutros programas (se o spike 1.1 o confirmar; senão, via motor).
- **Aceitação:** editar e apagar uma nota criada no Acrobat e voltar a abrir no Acrobat mostra a alteração.

### 1.4 Painel de comentários — M
- Lista lateral de todas as anotações: autor, data, página, tipo, texto, número de respostas.
- Filtros por autor, página, tipo e estado; pesquisa no texto dos comentários.
- Clicar num comentário leva à página e realça a anotação.
- **Responder** e **marcar estado** (Aceite / Rejeitado / Concluído / Nenhum) no formato-padrão (`IRT` + `State`).
- **Aceitação:** respostas e estados feitos no PYDEF aparecem como respostas e estados no Acrobat, e vice-versa.

### 1.5 Identidade do autor — S
- Definições: nome do autor (por omissão, o nome do utilizador do Windows), iniciais e cor própria.
- Todas as anotações novas levam este autor (`T`).

### 1.6 Operações em lote nos comentários (motor) — S
- `POST /annotations/remove` com filtros (todas, por autor, por tipo, por página) — útil antes de enviar a um cliente.
- `POST /annotations/flatten` — "achatar" comentários na página (deixam de ser editáveis).
- **Testes pytest:** contar anotações antes/depois; o resto do PDF fica idêntico (comparação de páginas renderizadas).

### 1.7 Organizar páginas — L
- **Motor (pikepdf):**
  - `POST /pages/merge` (vários PDFs → um), `/pages/split` (por intervalos ou a cada N páginas), `/pages/rotate`, `/pages/reorder`, `/pages/delete`, `/pages/extract`, `/pages/insert-blank`, `/pages/insert-from` (páginas de outro PDF numa posição).
  - Preservar marcadores, ligações internas, anotações e campos de formulário.
  - Se o PDF tiver assinatura digital, devolver aviso `signature_will_break` e só aplicar com confirmação.
- **Interface:** vista de organização em grelha de miniaturas; arrastar para reordenar; seleção múltipla; menus rodar/eliminar/extrair; arrastar outro PDF para a grelha para inserir; "Dividir…" e "Juntar ficheiros…" com diálogo.
- Após cada operação: recarregar no visualizador mantendo a página atual e o zoom; operação entra no anular/refazer (guardar os bytes anteriores).
- **Testes pytest:** cada rota com fixtures (incluindo PDF com marcadores, formulário e anotações); verificar contagem, ordem, rotação e que marcadores e anotações sobrevivem.
- **Aceitação:** juntar 3 PDFs, reordenar, apagar 2 páginas e guardar produz um PDF que o Acrobat abre sem avisos.

### 1.8 Formulários — M
- Preencher campos AcroForm (texto, caixa, rádio, lista, data) na própria página; tecla Tab passa ao campo seguinte.
- Pela interface se o spike o confirmar; senão `POST /forms/fill` com PyPDFForm.
- Testar acentos e o Euro (€) em fontes de formulário; se falharem, regenerar a aparência com uma fonte incluída (Liberation Sans).
- Formulários XFA: mostrar aviso "formulário XFA não suportado" (fora do âmbito).
- **Aceitação:** um formulário oficial português (p. ex. um modelo da AT ou da Segurança Social, sem dados reais) preenchido no PYDEF abre corretamente no Acrobat.

### 1.9 Assinatura desenhada ou escrita — S
- Criar assinatura: desenhar com rato/caneta, escrever o nome numa fonte manuscrita livre (licença OFL), ou importar imagem.
- Guardar até 3 assinaturas nas definições locais; colocar na página como carimbo (imagem) ou desenho, redimensionável.
- Deixar claro na interface que é uma **assinatura visual**, não uma assinatura digital (essa vem na fase 3).

### 1.10 Testes de interoperabilidade e uso real — M
- Conjunto de 20 PDFs de teste: gerados pelo Word, digitalizados, formulários, com comentários do Acrobat, cifrados, grandes.
- Lista de verificação manual: abrir cada resultado no Acrobat Reader e no Edge e confirmar comentários, páginas e campos.
- Testes ponta-a-ponta com `tauri-driver` + WebdriverIO no Windows para 3 fluxos: abrir→comentar→guardar; juntar→reordenar→guardar; preencher→assinar→guardar.
- Uma semana de uso no escritório antes do ponto de decisão A; registar falhas como tarefas.

---

## 5. Ordem e dependências

```
0.1 → 0.2 → 0.3 → 0.4 → 0.5 → 0.6
                 └→ 0.7 (em paralelo com 0.4)
0.4 → 1.1 (spike) → 1.2 → 1.3 → 1.4 → 1.5
                 └→ 1.6
0.5 + 0.7 → 1.7 (organizar páginas)
1.1 → 1.8 (formulários) → 1.9 (assinatura)
tudo → 1.10
```

Tamanhos: S ≈ 1–3 dias, M ≈ 1 semana, L ≈ 2 semanas, para uma pessoa (estimativa grosseira). Fase 0 ≈ 4–5 semanas; fase 1 ≈ 7–9 semanas.

---

## 6. Critérios para o ponto de decisão A

- [ ] Instalador funciona num PC do escritório sem Python nem internet.
- [ ] Comentar, responder, marcar estado, editar e apagar comentários interopera com o Acrobat nos 20 PDFs de teste.
- [ ] Juntar, dividir, rodar, reordenar, apagar e extrair páginas sem perder marcadores, anotações ou campos.
- [ ] Preencher pelo menos 3 formulários reais do escritório com acentos corretos.
- [ ] Uma semana de uso real sem precisar de abrir o Acrobat para estas tarefas.
- [ ] Verificação de licenças na CI sem AGPL/GPL.

---

## 7. Riscos específicos destas fases

| Risco | Sinal | Resposta |
|---|---|---|
| EmbedPDF não edita anotações de outros programas ou não suporta respostas | Spike 1.1 | Implementar no motor com pypdfium2 (`FPDFPage_GetAnnot`, `FPDFAnnot_SetStringValue`, `FPDFPage_RemoveAnnot`) e recarregar |
| EmbedPDF v2 deixa de receber correções | Sem lançamentos 2.x durante 3 meses | Manter PDF.js 6.x como plano B; a camada `viewer/` isola a dependência |
| Recarregar depois de cada operação de páginas é lento em PDFs grandes | > 2 s num PDF de 300 páginas | Usar as operações de páginas da própria engine do EmbedPDF (`deletePage`, `rotate`, `importPages`; confirmar no spike) nos casos simples; pikepdf só para juntar, dividir e reordenar |
| Nuitka falha a empacotar pikepdf ou pypdfium2 | Build 0.6 | Recorrer a PyInstaller em modo pasta (`onedir`) |
| WebView2 ausente em PCs antigos | Instalação num Windows 10 sem atualizações | Usar o modo *embedded bootstrapper* do instalador (+1,8 MB) |
