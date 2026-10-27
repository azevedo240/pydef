import { describe, expect, it, vi } from 'vitest';

import { createEngineClient, EngineError } from './client';

const conn = { baseUrl: 'http://127.0.0.1:5555', token: 'tok', version: '0.1.0' };

function jsonResponse(status: number, body: unknown): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json' },
  });
}

describe('createEngineClient', () => {
  it('envia o token em cada pedido', async () => {
    const fetchImpl = vi.fn().mockResolvedValue(jsonResponse(200, { ok: true, version: '0.1.0' }));
    const client = createEngineClient(conn, fetchImpl);

    await client.health();

    const [url, init] = fetchImpl.mock.calls[0] as [string, RequestInit];
    expect(url).toBe('http://127.0.0.1:5555/health');
    expect((init.headers as Record<string, string>).Authorization).toBe('Bearer tok');
  });

  it('envia os bytes do PDF em /pdf/info', async () => {
    const info = { pages: 2, encrypted: false, needs_password: false, has_form: false, has_signatures: false };
    const fetchImpl = vi.fn().mockResolvedValue(jsonResponse(200, info));
    const bytes = new Uint8Array([37, 80, 68, 70]).buffer;

    await expect(createEngineClient(conn, fetchImpl).pdfInfo(bytes)).resolves.toEqual(info);
    const init = fetchImpl.mock.calls[0][1] as RequestInit;
    expect(init.method).toBe('POST');
    expect(init.body).toBe(bytes);
  });

  it('converte o detalhe do erro num código', async () => {
    const fetchImpl = vi.fn().mockResolvedValue(jsonResponse(422, { detail: 'invalid_pdf' }));
    const error = await createEngineClient(conn, fetchImpl).pdfInfo(new ArrayBuffer(1)).catch((e) => e);
    expect(error).toBeInstanceOf(EngineError);
    expect(error).toMatchObject({ status: 422, code: 'invalid_pdf' });
  });

  it('distingue motor inacessível', async () => {
    const fetchImpl = vi.fn().mockRejectedValue(new TypeError('Failed to fetch'));
    const error = await createEngineClient(conn, fetchImpl).health().catch((e) => e);
    expect(error).toMatchObject({ status: 0, code: 'engine_unreachable' });
  });
});
