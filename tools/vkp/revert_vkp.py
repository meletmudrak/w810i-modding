"""VKP yamasının eski/yeni sütunlarını takas ederek geri alma yaması üretir.

Kullanım: revert_vkp.py <yama.vkp> <geri_alma.vkp>
"""
import re
import sys

# ADRES: ESKI YENI [; yorum]
LINE = re.compile(r'^([0-9A-Fa-f]+):\s*([0-9A-Fa-f]+)\s+([0-9A-Fa-f]+)\s*(;.*)?$')


def revert_text(text):
    out = []
    for number, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if not s or s[0] in ';+':
            out.append(line)
            continue
        m = LINE.match(s)
        if not m or len(m[2]) != len(m[3]):
            raise ValueError(f'{number}. satır çözülemedi: {s}')
        out.append(f'{m[1]}: {m[3]} {m[2]}' + (f' {m[4]}' if m[4] else ''))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    # latin-1: eski yamalardaki cp1251 yorumlar bayt bayt korunur
    with open(sys.argv[1], encoding='latin-1') as f:
        text = revert_text(f.read())
    with open(sys.argv[2], 'w', encoding='latin-1', newline='\n') as f:
        f.write('; REVERT\n' + text)
