import { PagePointerProvider } from '@embedpdf/plugin-interaction-manager/react';
import { RenderLayer } from '@embedpdf/plugin-render/react';
import { Rotate } from '@embedpdf/plugin-rotate/react';
import { Scroller } from '@embedpdf/plugin-scroll/react';
import { SearchLayer } from '@embedpdf/plugin-search/react';
import { SelectionLayer } from '@embedpdf/plugin-selection/react';
import { TilingLayer } from '@embedpdf/plugin-tiling/react';
import { Viewport } from '@embedpdf/plugin-viewport/react';

export function PageView({ documentId }: { documentId: string }) {
  return (
    <Viewport documentId={documentId} className="viewport">
      <Scroller
        documentId={documentId}
        renderPage={({ pageIndex }) => (
          <Rotate documentId={documentId} pageIndex={pageIndex} className="page">
            <PagePointerProvider documentId={documentId} pageIndex={pageIndex}>
              {/* Imagem de baixa resolução por baixo; os mosaicos dão nitidez ao zoom atual. */}
              <RenderLayer documentId={documentId} pageIndex={pageIndex} scale={1} />
              <TilingLayer documentId={documentId} pageIndex={pageIndex} />
              <SearchLayer
                documentId={documentId}
                pageIndex={pageIndex}
                highlightColor="rgba(255, 213, 0, 0.35)"
                activeHighlightColor="rgba(255, 140, 0, 0.55)"
              />
              <SelectionLayer documentId={documentId} pageIndex={pageIndex} />
            </PagePointerProvider>
          </Rotate>
        )}
      />
    </Viewport>
  );
}
