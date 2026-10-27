import { createPluginRegistration } from '@embedpdf/core';
import { DocumentManagerPluginPackage } from '@embedpdf/plugin-document-manager/react';
import { ExportPluginPackage } from '@embedpdf/plugin-export/react';
import { InteractionManagerPluginPackage } from '@embedpdf/plugin-interaction-manager/react';
import { PrintPluginPackage } from '@embedpdf/plugin-print/react';
import { RenderPluginPackage } from '@embedpdf/plugin-render/react';
import { RotatePluginPackage } from '@embedpdf/plugin-rotate/react';
import { ScrollPluginPackage } from '@embedpdf/plugin-scroll/react';
import { SearchPluginPackage } from '@embedpdf/plugin-search/react';
import { SelectionPluginPackage } from '@embedpdf/plugin-selection/react';
import { ThumbnailPluginPackage } from '@embedpdf/plugin-thumbnail/react';
import { TilingPluginPackage } from '@embedpdf/plugin-tiling/react';
import { ViewportPluginPackage } from '@embedpdf/plugin-viewport/react';
import { ZoomMode, ZoomPluginPackage } from '@embedpdf/plugin-zoom/react';

export const THUMBNAIL_WIDTH = 120;

export const plugins = [
  createPluginRegistration(DocumentManagerPluginPackage, { maxDocuments: 10 }),
  createPluginRegistration(ViewportPluginPackage, { viewportGap: 16 }),
  createPluginRegistration(ScrollPluginPackage, { defaultPageGap: 12 }),
  createPluginRegistration(RenderPluginPackage, { withForms: true, withAnnotations: true }),
  createPluginRegistration(TilingPluginPackage, { tileSize: 768, overlapPx: 2.5, extraRings: 0 }),
  createPluginRegistration(ZoomPluginPackage, { defaultZoomLevel: ZoomMode.FitWidth }),
  createPluginRegistration(RotatePluginPackage),
  createPluginRegistration(InteractionManagerPluginPackage),
  createPluginRegistration(SelectionPluginPackage),
  createPluginRegistration(SearchPluginPackage),
  createPluginRegistration(ThumbnailPluginPackage, { width: THUMBNAIL_WIDTH, gap: 12, labelHeight: 18 }),
  createPluginRegistration(ExportPluginPackage),
  createPluginRegistration(PrintPluginPackage),
];
