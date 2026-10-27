import { invoke } from '@tauri-apps/api/core';
import { open, save } from '@tauri-apps/plugin-dialog';

const PDF_FILTER = [{ name: 'Documento PDF', extensions: ['pdf'] }];

export async function pickPdf(): Promise<string | null> {
  const result = await open({ multiple: false, directory: false, filters: PDF_FILTER });
  return typeof result === 'string' ? result : null;
}

export async function pickSavePath(defaultPath?: string): Promise<string | null> {
  return save({ defaultPath, filters: PDF_FILTER });
}

export async function readPdf(path: string): Promise<ArrayBuffer> {
  return invoke<ArrayBuffer>('read_pdf', { path });
}

/** Escrita atómica feita no Rust (ficheiro temporário + renomear). */
export async function writePdf(path: string, bytes: ArrayBuffer): Promise<void> {
  await invoke('write_pdf', new Uint8Array(bytes), {
    headers: { 'x-path': encodeURIComponent(path) },
  });
}

export async function initialFile(): Promise<string | null> {
  return invoke<string | null>('initial_file');
}

/** Só no modo de desenvolvimento no navegador (sem Tauri): seletor de ficheiros do navegador. */
export function pickPdfInBrowser(): Promise<{ name: string; bytes: ArrayBuffer } | null> {
  return new Promise((resolve) => {
    const input = document.createElement('input');
    input.type = 'file';
    input.accept = 'application/pdf,.pdf';
    input.onchange = async () => {
      const file = input.files?.[0];
      resolve(file ? { name: file.name, bytes: await file.arrayBuffer() } : null);
    };
    input.oncancel = () => resolve(null);
    input.click();
  });
}

export function fileName(path: string): string {
  return path.split(/[\\/]/).pop() || path;
}

export function isPdfPath(path: string): boolean {
  return path.toLowerCase().endsWith('.pdf');
}
