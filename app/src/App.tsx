import { EmbedPDF } from '@embedpdf/core/react';
import { usePdfiumEngine } from '@embedpdf/engines/react';
import pdfiumWasmUrl from '@embedpdf/pdfium/pdfium.wasm?url';

import { useEngine, type EngineStatus } from './engine/useEngine';
import { plugins } from './viewer/plugins';
import { Workspace } from './Workspace';

// O worker do PDFium corre a partir de um URL blob:, onde um caminho relativo não resolve.
const WASM_URL = new URL(pdfiumWasmUrl, window.location.href).href;

export function App() {
  // fontFallback: null — nenhuma fonte é pedida à internet; o PDFium usa as fontes incorporadas
  // no PDF ou as suas fontes-padrão.
  const { engine: pdfium, isLoading, error } = usePdfiumEngine({
    wasmUrl: WASM_URL,
    worker: true,
    fontFallback: null,
  });
  const { status, restart } = useEngine();

  return (
    <div className="app">
      {error ? (
        <div className="fatal">Não foi possível iniciar o motor de PDF: {error.message}</div>
      ) : isLoading || !pdfium ? (
        <div className="fatal">A iniciar…</div>
      ) : (
        <EmbedPDF engine={pdfium} plugins={plugins}>
          {({ activeDocumentId, documentStates }) => (
            <Workspace
              activeDocumentId={activeDocumentId}
              documentStates={documentStates}
              engine={status.kind === 'ready' ? status.client : null}
            />
          )}
        </EmbedPDF>
      )}
      <StatusBar status={status} onRestart={restart} />
    </div>
  );
}

function StatusBar({ status, onRestart }: { status: EngineStatus; onRestart: () => void }) {
  return (
    <footer className="statusbar" aria-live="polite">
      {status.kind === 'connecting' && <span>A ligar ao motor…</span>}
      {status.kind === 'ready' && <span className="ok">Motor ligado (versão {status.version})</span>}
      {status.kind === 'error' && (
        <>
          <span className="err">Motor indisponível: {status.message}</span>
          <button type="button" onClick={onRestart}>Reiniciar motor</button>
        </>
      )}
    </footer>
  );
}
