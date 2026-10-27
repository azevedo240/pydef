import { useCallback, useEffect, useState } from 'react';

import { connectEngine, createEngineClient, restartEngine, type EngineClient } from './client';

export type EngineStatus =
  | { kind: 'connecting' }
  | { kind: 'ready'; client: EngineClient; version: string }
  | { kind: 'error'; message: string };

const HEALTH_INTERVAL_MS = 15_000;

/** Liga ao motor Python e vai verificando se continua vivo. */
export function useEngine() {
  const [status, setStatus] = useState<EngineStatus>({ kind: 'connecting' });

  const connect = useCallback(async (restart: boolean) => {
    setStatus({ kind: 'connecting' });
    try {
      const conn = restart ? await restartEngine() : await connectEngine();
      const client = createEngineClient(conn);
      const { version } = await client.health();
      setStatus({ kind: 'ready', client, version });
    } catch (error) {
      setStatus({ kind: 'error', message: error instanceof Error ? error.message : String(error) });
    }
  }, []);

  useEffect(() => {
    void connect(false);
  }, [connect]);

  useEffect(() => {
    if (status.kind !== 'ready') return;
    const timer = window.setInterval(() => {
      status.client.health().catch(() =>
        setStatus({ kind: 'error', message: 'O motor deixou de responder.' }),
      );
    }, HEALTH_INTERVAL_MS);
    return () => window.clearInterval(timer);
  }, [status]);

  return { status, restart: () => connect(true) };
}
