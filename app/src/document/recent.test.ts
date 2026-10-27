import { describe, expect, it } from 'vitest';

import { addRecent } from './recent';
import { fileName, isPdfPath } from './files';

describe('addRecent', () => {
  it('põe o ficheiro no topo sem duplicar (ignora maiúsculas no Windows)', () => {
    expect(addRecent(['C:\\a.pdf', 'C:\\b.pdf'], 'c:\\B.PDF')).toEqual(['c:\\B.PDF', 'C:\\a.pdf']);
  });

  it('limita o tamanho da lista', () => {
    const list = Array.from({ length: 10 }, (_, i) => `C:\\${i}.pdf`);
    const result = addRecent(list, 'C:\\novo.pdf');
    expect(result).toHaveLength(10);
    expect(result[0]).toBe('C:\\novo.pdf');
    expect(result).not.toContain('C:\\9.pdf');
  });
});

describe('fileName / isPdfPath', () => {
  it('extrai o nome com acentos de caminhos Windows', () => {
    expect(fileName('F:\\Clientes\\Contrato ação.pdf')).toBe('Contrato ação.pdf');
  });

  it('reconhece PDFs independentemente das maiúsculas', () => {
    expect(isPdfPath('X:\\DOC.PDF')).toBe(true);
    expect(isPdfPath('X:\\doc.docx')).toBe(false);
  });
});
