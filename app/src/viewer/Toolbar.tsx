import { useRotate } from '@embedpdf/plugin-rotate/react';
import { useScroll } from '@embedpdf/plugin-scroll/react';
import { useSearch } from '@embedpdf/plugin-search/react';
import { useZoom, ZoomMode } from '@embedpdf/plugin-zoom/react';
import { useEffect, useState, type FormEvent } from 'react';

interface ToolbarProps {
  documentId: string | null;
  recent: string[];
  onOpen: () => void;
  onOpenPath: (path: string) => void;
  onSave: () => void;
  onSaveAs: () => void;
  onPrint: () => void;
}

export function Toolbar({ documentId, recent, onOpen, onOpenPath, onSave, onSaveAs, onPrint }: ToolbarProps) {
  const hasDoc = documentId !== null;
  return (
    <header className="toolbar" role="toolbar" aria-label="Barra de ferramentas">
      <div className="toolbar__group">
        <button type="button" onClick={onOpen}>Abrir…</button>
        <RecentMenu recent={recent} onOpenPath={onOpenPath} />
        <button type="button" onClick={onSave} disabled={!hasDoc}>Guardar</button>
        <button type="button" onClick={onSaveAs} disabled={!hasDoc}>Guardar como…</button>
        <button type="button" onClick={onPrint} disabled={!hasDoc}>Imprimir</button>
      </div>
      {documentId && <DocumentControls key={documentId} documentId={documentId} />}
    </header>
  );
}

function RecentMenu({ recent, onOpenPath }: { recent: string[]; onOpenPath: (path: string) => void }) {
  if (recent.length === 0) return null;
  return (
    <select
      aria-label="Ficheiros recentes"
      value=""
      onChange={(e) => e.target.value && onOpenPath(e.target.value)}
    >
      <option value="">Recentes…</option>
      {recent.map((path) => (
        <option key={path} value={path} title={path}>
          {path.split(/[\\/]/).pop()}
        </option>
      ))}
    </select>
  );
}

function DocumentControls({ documentId }: { documentId: string }) {
  const { state: scrollState, provides: scroll } = useScroll(documentId);
  const { state: zoomState, provides: zoom } = useZoom(documentId);
  const { provides: rotate } = useRotate(documentId);
  const [pageInput, setPageInput] = useState('');

  useEffect(() => setPageInput(String(scrollState.currentPage)), [scrollState.currentPage]);

  const goToPage = (e: FormEvent) => {
    e.preventDefault();
    const n = Number.parseInt(pageInput, 10);
    if (n >= 1 && n <= scrollState.totalPages) scroll?.scrollToPage({ pageNumber: n });
    else setPageInput(String(scrollState.currentPage));
  };

  return (
    <>
      <form className="toolbar__group" onSubmit={goToPage}>
        <button type="button" onClick={() => scroll?.scrollToPreviousPage()} aria-label="Página anterior">‹</button>
        <input
          className="page-input"
          aria-label="Página atual"
          value={pageInput}
          onChange={(e) => setPageInput(e.target.value)}
          inputMode="numeric"
        />
        <span>/ {scrollState.totalPages}</span>
        <button type="button" onClick={() => scroll?.scrollToNextPage()} aria-label="Página seguinte">›</button>
      </form>
      <div className="toolbar__group">
        <button type="button" onClick={() => zoom?.zoomOut()} aria-label="Reduzir">−</button>
        <span className="zoom-value">{Math.round(zoomState.currentZoomLevel * 100)}%</span>
        <button type="button" onClick={() => zoom?.zoomIn()} aria-label="Ampliar">+</button>
        <button type="button" onClick={() => zoom?.requestZoom(ZoomMode.FitWidth)}>Largura</button>
        <button type="button" onClick={() => zoom?.requestZoom(ZoomMode.FitPage)}>Página</button>
        <button type="button" onClick={() => rotate?.rotateForward()} aria-label="Rodar a vista">⟳</button>
      </div>
      <SearchBox documentId={documentId} />
    </>
  );
}

function SearchBox({ documentId }: { documentId: string }) {
  const { state, provides: search } = useSearch(documentId);
  const { provides: scroll } = useScroll(documentId);
  const [query, setQuery] = useState('');

  // O plugin de pesquisa só marca o resultado ativo; o salto até ele é feito aqui.
  const active = state.results[state.activeResultIndex];
  useEffect(() => {
    if (!active || !scroll) return;
    const rect = active.rects[0];
    scroll.scrollToPage({
      pageNumber: active.pageIndex + 1,
      pageCoordinates: rect ? { x: rect.origin.x, y: rect.origin.y } : undefined,
      behavior: 'smooth',
      alignY: 30,
    });
  }, [active, scroll]);

  const submit = (e: FormEvent) => {
    e.preventDefault();
    if (!search) return;
    if (query.trim() === '') {
      search.stopSearch();
      return;
    }
    search
      .searchAllPages(query.trim())
      .toPromise()
      .then((result) => {
        if (result.results.length > 0) search.goToResult(0);
      })
      .catch(() => undefined);
  };

  return (
    <form className="toolbar__group toolbar__search" onSubmit={submit} role="search">
      <input
        type="search"
        placeholder="Pesquisar no documento"
        aria-label="Pesquisar no documento"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />
      {state.total > 0 && (
        <>
          <span className="search-count">
            {state.activeResultIndex + 1} de {state.total}
          </span>
          <button type="button" onClick={() => search?.previousResult()} aria-label="Resultado anterior">↑</button>
          <button type="button" onClick={() => search?.nextResult()} aria-label="Resultado seguinte">↓</button>
        </>
      )}
    </form>
  );
}
