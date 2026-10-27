const KEY = 'pydef.recentFiles';
export const MAX_RECENT = 10;

export function addRecent(list: readonly string[], path: string, max = MAX_RECENT): string[] {
  const key = path.toLowerCase();
  return [path, ...list.filter((p) => p.toLowerCase() !== key)].slice(0, max);
}

export function loadRecent(): string[] {
  try {
    const raw = localStorage.getItem(KEY);
    const parsed: unknown = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed.filter((p): p is string => typeof p === 'string') : [];
  } catch {
    return [];
  }
}

export function saveRecent(list: readonly string[]): void {
  try {
    localStorage.setItem(KEY, JSON.stringify(list));
  } catch {
    // armazenamento indisponível: a lista de recentes é só uma conveniência
  }
}
