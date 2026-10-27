import type { DocumentState } from '@embedpdf/core';
import { isTauri } from '@tauri-apps/api/core';
import { getCurrentWebview } from '@tauri-apps/api/webview';
import { ask, message } from '@tauri-apps/plugin-dialog';
import { useDocumentManagerCapability } from '@embedpdf/plugin-document-manager/react';
import { useExportCapability } from '@embedpdf/plugin-export/react';
import { usePrintCapability } from '@embedpdf/plugin-print/react';
import { PdfErrorCode } from '@embedpdf/models';
import { useCallback, useEffect, useRef, useState } from 'react';

import {
  fileName,
  initialFile,
  isPdfPath,
  pickPdf,
  pickPdfInBrowser,
  pickSavePath,
  readPdf,
  writePdf,
} from './document/files';
import { addRecent, loadRecent, saveRecent } from './document/recent';
import type { EngineClient } from './engine/client';
import { PageView } from './viewer/PageView';
import { Thumbnails } from './viewer/Thumbnails';
import { Toolbar } from './viewer/Toolbar';

interface DocMeta {
  /** null quando aberto no modo de desenvolvimento no navegador. */
  path: string | null;
  hasSignatures: boolean;
}

interface WorkspaceProps {
  activeDocumentId: string | null;
  documentStates: DocumentState[];
  engine: EngineClient | null;
}

function errorText(error: unknown): string {
  if (error && typeof error === 'object' && 'message' in error) return String(error.message);
  return String(error);
}

export function Workspace({ activeDocumentId, documentStates, engine }: WorkspaceProps) {
  const { provides: docs } = useDocumentManagerCapability();
  const { provides: exporter } = useExportCapability();
  const { provides: printer } = usePrintCapability();
  const [meta, setMeta] = useState<Record<string, DocMeta>>({});
  const [recent, setRecent] = useState<string[]>(loadRecent);
  const engineRef = useRef(engine);
  engineRef.current = engine;

  const rememberRecent = useCallback((path: string) => {
    setRecent((list) => {
      const next = addRecent(list, path);
      saveRecent(next);
      return next;
    });
  }, []);

  const openBytes = useCallback(
    async (bytes: ArrayBuffer, name: string, path: string | null) => {
      if (!docs) return;
      // A informação do motor é opcional: sem motor o PDF abre na mesma.
      const info = await engineRef.current?.pdfInfo(bytes).catch(() => null);
      const { documentId } = await docs.openDocumentBuffer({ buffer: bytes, name }).toPromise();
      setMeta((m) => ({ ...m, [documentId]: { path, hasSignatures: Boolean(info?.has_signatures) } }));
      if (path) rememberRecent(path);
    },
    [docs, rememberRecent],
  );

  const openPath = useCallback(
    async (path: string) => {
      try {
        await openBytes(await readPdf(path), fileName(path), path);
      } catch (error) {
        await message(`Não foi possível abrir ${fileName(path)}.\n\n${errorText(error)}`, {
          title: 'PYDEF',
          kind: 'error',
        });
      }
    },
    [openBytes],
  );

  // Ficheiro passado ao abrir um .pdf com duplo clique (só uma vez, no arranque).
  const initialOpened = useRef(false);
  useEffect(() => {
    if (!docs || !isTauri() || initialOpened.current) return;
    initialOpened.current = true;
    void initialFile().then((path) => {
      if (path) void openPath(path);
    });
  }, [docs, openPath]);

  // Só em desenvolvimento no navegador: abrir um PDF por URL (testes manuais e automáticos).
  useEffect(() => {
    if (!import.meta.env.DEV || isTauri()) return;
    const w = window as unknown as { __pydefOpenUrl?: (url: string) => Promise<void> };
    w.__pydefOpenUrl = async (url) => {
      const bytes = await (await fetch(url)).arrayBuffer();
      await openBytes(bytes, decodeURIComponent(url.split('/').pop() ?? 'documento.pdf'), null);
    };
    return () => {
      delete w.__pydefOpenUrl;
    };
  }, [openBytes]);

  // Arrastar ficheiros para a janela.
  useEffect(() => {
    if (!isTauri()) return;
    const unlisten = getCurrentWebview().onDragDropEvent((event) => {
      if (event.payload.type === 'drop') {
        event.payload.paths.filter(isPdfPath).forEach((p) => void openPath(p));
      }
    });
    return () => {
      void unlisten.then((fn) => fn());
    };
  }, [openPath]);

  const openDialog = async () => {
    if (!isTauri()) {
      const picked = await pickPdfInBrowser();
      if (picked) await openBytes(picked.bytes, picked.name, null);
      return;
    }
    const path = await pickPdf();
    if (path) await openPath(path);
  };

  const writeActive = async (path: string) => {
    if (!activeDocumentId || !exporter) return;
    if (!isTauri()) {
      exporter.forDocument(activeDocumentId).download();
      return;
    }
    const current = meta[activeDocumentId];
    if (current?.hasSignatures) {
      const proceed = await ask(
        'Este PDF tem assinaturas digitais. Guardar pode invalidá-las. Continuar?',
        { title: 'PYDEF', kind: 'warning', okLabel: 'Guardar', cancelLabel: 'Cancelar' },
      );
      if (!proceed) return;
    }
    try {
      const bytes = await exporter.forDocument(activeDocumentId).saveAsCopy().toPromise();
      await writePdf(path, bytes);
      setMeta((m) => ({ ...m, [activeDocumentId]: { ...m[activeDocumentId], path } }));
      rememberRecent(path);
    } catch (error) {
      await message(`Não foi possível guardar.\n\n${errorText(error)}`, { title: 'PYDEF', kind: 'error' });
    }
  };

  const save = async () => {
    const path = activeDocumentId ? meta[activeDocumentId]?.path : undefined;
    if (path) await writeActive(path);
    else await saveAs();
  };

  const saveAs = async () => {
    if (!activeDocumentId) return;
    if (!isTauri()) return writeActive('');
    const current = meta[activeDocumentId]?.path ?? undefined;
    const path = await pickSavePath(current);
    if (path) await writeActive(path);
  };

  const print = () => {
    if (activeDocumentId) printer?.forDocument(activeDocumentId).print();
  };

  const active = documentStates.find((d) => d.id === activeDocumentId) ?? null;

  return (
    <div className="workspace">
      <Toolbar
        documentId={active?.status === 'loaded' ? active.id : null}
        recent={recent}
        onOpen={openDialog}
        onOpenPath={openPath}
        onSave={save}
        onSaveAs={saveAs}
        onPrint={print}
      />
      {documentStates.length > 0 && (
        <nav className="tabs" aria-label="Documentos abertos">
          {documentStates.map((d) => (
            <div key={d.id} className={`tab${d.id === activeDocumentId ? ' tab--active' : ''}`}>
              <button type="button" onClick={() => docs?.setActiveDocument(d.id)} title={meta[d.id]?.path ?? undefined}>
                {d.name ?? 'Documento'}
              </button>
              <button
                type="button"
                aria-label={`Fechar ${d.name ?? 'documento'}`}
                onClick={() => docs?.closeDocument(d.id)}
              >
                ×
              </button>
            </div>
          ))}
        </nav>
      )}
      <main className="content">
        {!active && <EmptyState onOpen={openDialog} />}
        {active?.status === 'loading' && <div className="center">A abrir {active.name}…</div>}
        {active?.status === 'error' && <DocumentError state={active} onRetry={(pw) => docs?.retryDocument(active.id, { password: pw })} />}
        {active?.status === 'loaded' && (
          <>
            <aside className="sidebar">
              <Thumbnails documentId={active.id} />
            </aside>
            <PageView documentId={active.id} />
          </>
        )}
      </main>
    </div>
  );
}

function EmptyState({ onOpen }: { onOpen: () => void }) {
  return (
    <div className="center empty">
      <p>Arraste um PDF para aqui ou</p>
      <button type="button" className="primary" onClick={onOpen}>
        Abrir PDF…
      </button>
    </div>
  );
}

function DocumentError({ state, onRetry }: { state: DocumentState; onRetry: (password: string) => void }) {
  const [password, setPassword] = useState('');
  if (state.errorCode === PdfErrorCode.Password) {
    return (
      <form
        className="center password"
        onSubmit={(e) => {
          e.preventDefault();
          onRetry(password);
        }}
      >
        <p>
          <strong>{state.name}</strong> está protegido por palavra-passe.
          {state.passwordProvided && ' A palavra-passe não está correta.'}
        </p>
        <input
          type="password"
          autoFocus
          aria-label="Palavra-passe do documento"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <button type="submit" className="primary">Abrir</button>
      </form>
    );
  }
  return <div className="center err">Não foi possível abrir {state.name}: {state.error}</div>;
}
