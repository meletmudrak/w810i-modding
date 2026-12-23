"""FS .raw dökümünden gömülü SWF'leri ve tar (ustar) girdilerini çıkarır.

Kullanım: carve_fs.py <FS.raw> <cikti_klasoru>
Dosyaların dökümde bitişik durduğu varsayılır; parçalı dosyalar bozuk çıkabilir.
"""
import os
import re
import struct
import sys


def carve_swf(data):
    for m in re.finditer(rb'FWS[\x03-\x08]', data):
        start = m.start()
        size = struct.unpack_from('<I', data, start + 4)[0]
        if 21 < size <= len(data) - start and data[start + size - 2:start + size] == b'\0\0':
            yield start, data[start:start + size]


def carve_tar(data):
    for m in re.finditer(rb'ustar', data):
        head = m.start() - 257
        if head < 0 or head % 512:
            continue
        name = data[head:head + 100].split(b'\0')[0].decode('latin-1')
        try:
            size = int(data[head + 124:head + 136].strip(b'\0 '), 8)
        except ValueError:
            continue
        if name and 0 < size <= len(data) - head - 512:
            yield head, name, data[head + 512:head + 512 + size]


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], 'rb') as f:
        data = f.read()
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for i, (off, body) in enumerate(carve_swf(data)):
        name = f'fw_swf_{i}.swf'
        with open(os.path.join(out, name), 'wb') as f:
            f.write(body)
        print(f'0x{off:06x} {len(body):7d} {name}')
    for off, name, body in carve_tar(data):
        safe = f'{off:06x}_' + re.sub(r'[^A-Za-z0-9._+-]', '_', name)
        with open(os.path.join(out, safe), 'wb') as f:
            f.write(body)
        print(f'0x{off:06x} {len(body):7d} {safe}')
