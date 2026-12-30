#!/usr/bin/env python3
"""De-quicken the dex embedded in a vdex 010 (Android 8.1) file.

Mirrors vdexExtractor/src/vdex/vdex_decompiler_010.c + vdex_backend_010.c.
"""
import hashlib
import re
import struct
import sys
import zlib

HERE = __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0]


def load_widths(hdr):
    W = {'k10x': 1, 'k12x': 1, 'k11n': 1, 'k11x': 1, 'k10t': 1,
         'k20t': 2, 'k22x': 2, 'k21t': 2, 'k21s': 2, 'k21h': 2, 'k21c': 2,
         'k23x': 2, 'k22b': 2, 'k22t': 2, 'k22s': 2, 'k22c': 2,
         'k32x': 3, 'k30t': 3, 'k31t': 3, 'k31i': 3, 'k31c': 3, 'k35c': 3, 'k3rc': 3,
         'k45cc': 4, 'k4rcc': 4, 'k51l': 5}
    w = [None] * 256
    for line in open(hdr, encoding='utf-8', errors='replace'):
        m = re.match(r'\s*V\((0x[0-9A-Fa-f]+),\s*\w+,\s*"[^"]+",\s*(k\w+),', line)
        if m:
            op = int(m.group(1), 16)
            if op < 256:
                w[op] = W[m.group(2)]
    return w


QC = {
    0xE3: (0x52, 'iget'), 0xE4: (0x53, 'iget-wide'), 0xE5: (0x54, 'iget-object'),
    0xE6: (0x59, 'iput'), 0xE7: (0x5A, 'iput-wide'), 0xE8: (0x5B, 'iput-object'),
    0xE9: (0x6E, 'invoke-virtual'), 0xEA: (0x74, 'invoke-virtual/range'),
    0xEB: (0x5C, 'iput-boolean'), 0xEC: (0x5D, 'iput-byte'), 0xED: (0x5E, 'iput-char'),
    0xEE: (0x5F, 'iput-short'), 0xEF: (0x55, 'iget-boolean'), 0xF0: (0x56, 'iget-byte'),
    0xF1: (0x57, 'iget-char'), 0xF2: (0x58, 'iget-short'),
}


def main():
    vdex_path, dex_out, hdr = sys.argv[1], sys.argv[2], sys.argv[3]
    widths = load_widths(hdr)
    assert all(w is not None for w in widths), [i for i, w in enumerate(widths) if w is None]
    v = open(vdex_path, 'rb').read()
    assert v[:4] == b'vdex' and v[4:8] == b'010\x00'
    n, dexsz, depssz, qsz = struct.unpack_from('<IIII', v, 8)
    assert n == 1
    dex_off = 28
    qoff = dex_off + dexsz + depssz
    q = v[qoff:qoff + qsz]
    dex = bytearray(v[dex_off:dex_off + dexsz])
    assert dex[:4] == b'dex\n'
    print('dex size', len(dex), 'quick info', qsz)

    idx_start = struct.unpack_from('<I', q, qsz - 4)[0]
    entries_end = qsz - 4
    pairs = []
    off = idx_start
    while off < entries_end:
        co, pt = struct.unpack_from('<II', q, off)
        pairs.append((co, pt))
        off += 8
    print('code items with quick info:', len(pairs))

    stats = {}
    total_indices = 0
    for ci, (code_off, qptr) in enumerate(pairs):
        size = struct.unpack_from('<I', q, qptr)[0]
        data = list(struct.unpack_from('<%dH' % (size // 2), q, qptr + 4))
        total_indices += len(data)
        cur = 0
        regs, ins, outs, tries, dbg, ninsns = struct.unpack_from('<HHHHII', dex, code_off)
        base = code_off + 16
        units = list(struct.unpack_from('<%dH' % ninsns, dex, base))
        p = 0
        while p < ninsns:
            u0 = units[p]
            op = u0 & 0xFF
            if op == 0 and u0 != 0:
                hi = u0 >> 8
                if hi == 1:
                    w = 4 + 2 * units[p + 1]
                elif hi == 2:
                    w = 2 + 4 * units[p + 1]
                elif hi == 3:
                    ew = units[p + 1]
                    cnt = units[p + 2] | (units[p + 3] << 16)
                    w = 4 + (ew * cnt + 1) // 2
                else:
                    raise SystemExit('bad payload %04x at code %x pc %d' % (u0, code_off, p))
                p += w
                continue
            if op == 0x73:  # return-void-no-barrier
                units[p] = (u0 & 0xFF00) | 0x0E
                stats['return-void'] = stats.get('return-void', 0) + 1
            elif op == 0x00:  # nop -> maybe check-cast
                if cur < len(data):
                    r = data[cur]; cur += 1
                    if r != 0xFFFF:
                        if cur >= len(data):
                            raise SystemExit('check-cast missing type at code %x pc %d' % (code_off, p))
                        t = data[cur]; cur += 1
                        units[p] = (r << 8) | 0x1F
                        units[p + 1] = t
                        stats['check-cast'] = stats.get('check-cast', 0) + 1
                    else:
                        stats['nop'] = stats.get('nop', 0) + 1
                else:
                    stats['nop-nodata'] = stats.get('nop-nodata', 0) + 1
            elif op in QC:
                if cur >= len(data):
                    raise SystemExit('quick op %02x needs index, exhausted at code %x pc %d' % (op, code_off, p))
                idx = data[cur]; cur += 1
                newop, nm = QC[op]
                units[p] = (u0 & 0xFF00) | newop
                units[p + 1] = idx
                stats[nm] = stats.get(nm, 0) + 1
            elif op == 0x26:  # fill-array-data carries a marker too
                if cur < len(data):
                    marker = data[cur]; cur += 1
                    stats['fill-marker'] = stats.get('fill-marker', 0) + 1
                    if marker != 0xFFFF:
                        stats['fill-marker-nonffff'] = stats.get('fill-marker-nonffff', 0) + 1
            p += widths[op]
        if p != ninsns:
            raise SystemExit('width walk mismatch at code %x: %d != %d' % (code_off, p, ninsns))
        if cur != len(data):
            print('WARN quick data leftover at code %x: %d/%d %s' % (
                code_off, cur, len(data), ['%04x' % x for x in data[cur:]]))
        struct.pack_into('<%dH' % ninsns, dex, base, *units)

    print('stats:', stats, 'indices consumed', total_indices)

    # second pass: every method in the dex, convert return-void-no-barrier
    def u4(o):
        return struct.unpack_from('<I', dex, o)[0]

    def uleb(o):
        r = 0
        s = 0
        while True:
            b = dex[o]; o += 1
            r |= (b & 0x7F) << s
            if not b & 0x80:
                return r, o
            s += 7

    vals = struct.unpack_from('<12I', dex, 0x38)
    class_sz, class_off = vals[10], vals[11]
    all_codes = set()
    for i in range(class_sz):
        cdata = u4(class_off + 32 * i + 24)
        if not cdata:
            continue
        o = cdata
        sf, o = uleb(o); inf, o = uleb(o); dm, o = uleb(o); vm, o = uleb(o)
        for _ in range(sf + inf):
            _, o = uleb(o); _, o = uleb(o)
        for cnt in (dm, vm):
            for _ in range(cnt):
                _, o = uleb(o); _, o = uleb(o); co, o = uleb(o)
                if co:
                    all_codes.add(co)
    extra = 0
    pair_set = set(co for co, _ in pairs)
    for co in all_codes:
        if co in pair_set:
            continue
        regs, ins, outs, tries, dbg, ninsns = struct.unpack_from('<HHHHII', dex, co)
        base = co + 16
        units = list(struct.unpack_from('<%dH' % ninsns, dex, base))
        ch = False
        p = 0
        while p < ninsns:
            u0 = units[p]; op = u0 & 0xFF
            if op == 0 and u0 != 0:
                hi = u0 >> 8
                if hi == 1:
                    w = 4 + 2 * units[p + 1]
                elif hi == 2:
                    w = 2 + 4 * units[p + 1]
                else:
                    ew = units[p + 1]; cnt = units[p + 2] | (units[p + 3] << 16)
                    w = 4 + (ew * cnt + 1) // 2
            else:
                w = widths[op]
                if op == 0x73:
                    units[p] = (u0 & 0xFF00) | 0x0E
                    ch = True
                elif op in QC:
                    raise SystemExit('unexpected quick op %02x in non-quick method %x' % (op, co))
            p += w
        if p != ninsns:
            raise SystemExit('width mismatch at %x' % co)
        if ch:
            extra += 1
            struct.pack_into('<%dH' % ninsns, dex, base, *units)
    print('extra return-void-no-barrier methods:', extra)

    # dex checksum + signature
    orig_crc = struct.unpack_from('<I', dex, 8)[0]
    new_crc = zlib.adler32(bytes(dex[12:])) & 0xFFFFFFFF
    print('crc orig %08x new %08x %s' % (orig_crc, new_crc, 'MATCH' if orig_crc == new_crc else 'MISMATCH'))
    struct.pack_into('<I', dex, 8, 0)
    struct.pack_into('<I', dex, 8, zlib.adler32(bytes(dex[12:])) & 0xFFFFFFFF)
    dex[12:32] = hashlib.sha1(bytes(dex[32:])).digest()
    open(dex_out, 'wb').write(bytes(dex))
    print('wrote', dex_out, len(dex), 'sha1', hashlib.sha1(dex).hexdigest())


if __name__ == '__main__':
    main()
