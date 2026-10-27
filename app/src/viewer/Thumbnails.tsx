import { useScroll } from '@embedpdf/plugin-scroll/react';
import { ThumbImg, ThumbnailsPane } from '@embedpdf/plugin-thumbnail/react';

export function Thumbnails({ documentId }: { documentId: string }) {
  const { state, provides: scroll } = useScroll(documentId);

  return (
    <ThumbnailsPane documentId={documentId} className="thumbnails">
      {(meta: { pageIndex: number; top: number; wrapperHeight: number; width: number; height: number }) => {
        const current = state.currentPage === meta.pageIndex + 1;
        return (
          <button
            key={meta.pageIndex}
            type="button"
            className={`thumb${current ? ' thumb--current' : ''}`}
            style={{ top: meta.top, height: meta.wrapperHeight }}
            onClick={() => scroll?.scrollToPage({ pageNumber: meta.pageIndex + 1 })}
            aria-label={`Página ${meta.pageIndex + 1}`}
            aria-current={current ? 'page' : undefined}
          >
            <ThumbImg documentId={documentId} meta={meta as never} style={{ width: meta.width, height: meta.height }} />
            <span className="thumb__label">{meta.pageIndex + 1}</span>
          </button>
        );
      }}
    </ThumbnailsPane>
  );
}
