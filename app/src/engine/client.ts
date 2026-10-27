import { invoke, isTauri } from '@tauri-apps/api/core';

export interface EngineConnection {
  baseUrl: string;
  token: string;
  version: string;
}

export interface PdfInfo {
  pages: number | null;
  encrypted: boolean;
  needs_password: boolean;
  has_form: boolean | null;
  has_signatures: boolean | null;
}

export class EngineError extends Error {
  constructor(
    readonly status: number,
    readonly code: string,
  ) {
    super(code);
    this.name = 'EngineError';
  }
}

/** Pede ao shell Tauri a porta e o token do motor (lança-o se ainda não estiver a correr). */
export async function connectEngine(): Promise<EngineConnection> {
  if (isTauri()) return invoke<EngineConnection>('engine_info');
  // Fora do Tauri (vite dev no navegador): motor lançado à mão, ligação nas variáveis de ambiente.
  const baseUrl = import.meta.env.VITE_PYDEF_ENGINE_URL as string | undefined;
  const token = import.meta.env.VITE_PYDEF_ENGINE_TOKEN as string | undefined;
  if (!baseUrl || !token) throw new EngineError(0, 'engine_unavailable');
  return { baseUrl, token, version: 'dev' };
}

export async function restartEngine(): Promise<EngineConnection> {
  return invoke<EngineConnection>('restart_engine');
}

export function createEngineClient(conn: EngineConnection, fetchImpl: typeof fetch = fetch) {
  async function request<T>(path: string, init: RequestInit): Promise<T> {
    let response: Response;
    try {
      response = await fetchImpl(`${conn.baseUrl}${path}`, {
        ...init,
        headers: { ...init.headers, Authorization: `Bearer ${conn.token}` },
      });
    } catch {
      throw new EngineError(0, 'engine_unreachable');
    }
    if (!response.ok) {
      let code = `http_${response.status}`;
      try {
        const body = (await response.json()) as { detail?: unknown };
        if (typeof body.detail === 'string') code = body.detail;
      } catch {
        // corpo não é JSON: fica o código HTTP
      }
      throw new EngineError(response.status, code);
    }
    return (await response.json()) as T;
  }

  return {
    health: () => request<{ ok: boolean; version: string }>('/health', { method: 'GET' }),
    pdfInfo: (bytes: ArrayBuffer) =>
      request<PdfInfo>('/pdf/info', {
        method: 'POST',
        headers: { 'Content-Type': 'application/pdf' },
        body: bytes,
      }),
  };
}

export type EngineClient = ReturnType<typeof createEngineClient>;
