#!/usr/bin/env python3
"""Replace SystemUI.odex / SystemUI.vdex in the Readom system image.

Reads the baseline image (brightness + cover-hall build), moves the two oat
files to the big free run in block group 1, and fixes up the block bitmap,
group descriptor (crc16), superblock free count, inode size/blocks/extents.
Only the blocks of these two files and the free run are touched.
"""
import argparse
import hashlib
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ext4_tools

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, 'work')
BASE = os.path.join(WORK, 'system.before-ui.img')
BASE_SHA = '1491ef75d33d3bb2d8a305700a7dba47c79512839b9aa7d483a9d204ef2591d0'
ODEX = '/priv-app/SystemUI/oat/arm/SystemUI.odex'
VDEX = '/priv-app/SystemUI/oat/arm/SystemUI.vdex'


def sha(b):
    return hashlib.sha256(b).hexdigest()


_T = []
for _i in range(256):
    _c = _i
    for _ in range(8):
        _c = (_c >> 1) ^ 0xA001 if _c & 1 else _c >> 1
    _T.append(_c & 0xFFFF)


def crc16(crc, data):
    for b in data:
        crc = ((crc >> 8) ^ _T[(crc ^ b) & 0xFF]) & 0xFFFF
    return crc


def group_desc_crc(sb, g, desc):
    uuid = sb[0x68:0x78]
    d = bytearray(desc)
    struct.pack_into('<H', d, 0x1E, 0)
    c = 0xFFFF
    c = crc16(c, uuid)
    c = crc16(c, struct.pack('<I', g))
    c = crc16(c, bytes(d[:0x1E]))
    if len(d) > 0x20:
        c = crc16(c, bytes(d[0x20:]))
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--odex', default=os.path.join(WORK, 'ui-work', 'SystemUI.odex'))
    ap.add_argument('--vdex', default=os.path.join(WORK, 'ui-work', 'SystemUI.vdex'))
    ap.add_argument('--base', default=BASE)
    ap.add_argument('--out', default=os.path.join(WORK, 'system-ui.img'))
    a = ap.parse_args()

    assert sha(open(a.base, 'rb').read()) == BASE_SHA, 'baseline image hash mismatch'
    b = bytearray(open(a.base, 'rb').read())
    bs = 4096
    inodes_count = struct.unpack_from('<I', b, 1024)[0]
    blocks_count = struct.unpack_from('<I', b, 1024 + 4)[0]
    sb_free_old = struct.unpack_from('<I', b, 1024 + 0x0C)[0]
    bpg = struct.unpack_from('<I', b, 1024 + 0x20)[0]
    inodes_per_group = struct.unpack_from('<I', b, 1024 + 0x28)[0]
    inode_size = struct.unpack_from('<H', b, 1024 + 0x58)[0]
    desc_size = struct.unpack_from('<H', b, 1024 + 0xFE)[0] or 32
    gdt_block = 2 if bs == 1024 else 1

    def gd_off(g):
        return gdt_block * bs + g * desc_size

    def gd(g):
        return b[gd_off(g):gd_off(g) + desc_size]

    def inode_off(num):
        g = (num - 1) // inodes_per_group
        idx = (num - 1) % inodes_per_group
        itbl = struct.unpack_from('<I', gd(g), 8)[0]
        return itbl * bs + idx * inode_size

    def inode(num):
        o = inode_off(num)
        return o, b[o:o + inode_size]

    def extent_inode(num):
        o, raw = inode(num)
        assert struct.unpack_from('<I', raw, 0x20)[0] & 0x80000, 'not extent inode'
        ib = raw[0x28:0x58]
        assert struct.unpack_from('<H', ib, 0)[0] == 0xF30A
        entries, mx, depth = struct.unpack_from('<HHH', ib, 2)
        assert depth == 0
        out = []
        for i in range(entries):
            eb, el, hi, lo = struct.unpack_from('<IHHI', ib, 12 + i * 12)
            n = el & 0x7FFF
            out.append((eb, n, lo | (hi << 32)))
        return o, raw, out

    def runs_of(exts):
        res = []
        for eb, n, start in exts:
            res.append((start, n))
        return res

    # local ext4 inode numbers via dir walk
    e = ext4_tools.Ext4(a.base)
    odex_ino = e.find(ODEX)
    vdex_ino = e.find(VDEX)
    e.close()
    print('inodes: odex %d vdex %d' % (odex_ino, vdex_ino))

    data = {}
    for name, ino, path in (('odex', odex_ino, a.odex), ('vdex', vdex_ino, a.vdex)):
        o, raw, exts = extent_inode(ino)
        size = struct.unpack_from('<I', raw, 4)[0] | (struct.unpack_from('<I', raw, 0x6C)[0] << 32)
        runs = runs_of(exts)
        print(name, 'size', size, 'extents', runs)
        data[name] = dict(ino=ino, off=o, raw=bytearray(raw), old_size=size, old_runs=runs,
                          new=b'')
        data[name]['new'] = open(path, 'rb').read()
    old_blocks = []
    for name in ('odex', 'vdex'):
        for start, n in data[name]['old_runs']:
            old_blocks.extend(range(start, start + n))
    old_set = set(old_blocks)
    print('old blocks total', len(old_blocks))

    # find free run in group 1
    g1 = gd(1)
    bb1 = struct.unpack_from('<I', g1, 0)[0]
    bm = bytearray(b[bb1 * bs:(bb1 + 1) * bs])

    def bit_get(buf, idx):
        return (buf[idx >> 3] >> (idx & 7)) & 1

    def bit_set(buf, idx, val):
        if val:
            buf[idx >> 3] |= 1 << (idx & 7)
        else:
            buf[idx >> 3] &= ~(1 << (idx & 7)) & 0xFF

    # block bitmap: 1 = in use, 0 = free
    need = 0
    for name in ('odex', 'vdex'):
        need += (len(data[name]['new']) + bs - 1) // bs
    run_start = None
    run_len = 0
    for i in range(bpg):
        blk = bpg + i
        if blk >= blocks_count:
            break
        if bit_get(bm, i) == 0:
            if run_len == 0:
                run_start = blk
            run_len += 1
            if run_len >= need:
                break
        else:
            run_len = 0
    assert run_len >= need, 'no free run of %d blocks (best %d)' % (need, run_len)
    print('free run', run_start, 'len at least', run_len)

    # layout
    cur = run_start
    for name in ('odex', 'vdex'):
        d = data[name]
        nb = (len(d['new']) + bs - 1) // bs
        d['new_start'] = cur
        d['new_blocks'] = nb
        cur += nb
        print(name, '-> blocks', d['new_start'], nb, 'size', len(d['new']))
    assert set(range(run_start, cur)) & old_set == set()

    # bitmap: allocate new, free old
    for name in ('odex', 'vdex'):
        d = data[name]
        for blk in range(d['new_start'], d['new_start'] + d['new_blocks']):
            assert blk // bpg == 1
            assert bit_get(bm, blk - bpg) == 0
            bit_set(bm, blk - bpg, 1)  # 1 = allocated
    for blk in old_set:
        assert blk // bpg == 1
        assert bit_get(bm, blk - bpg) == 1
        bit_set(bm, blk - bpg, 0)  # 0 = free
    b[bb1 * bs:(bb1 + 1) * bs] = bm

    # group 1 descriptor free count
    g1_new = bytearray(g1)
    g1_free_old = struct.unpack_from('<H', g1_new, 12)[0]
    delta = len(old_blocks) - (cur - run_start)
    assert g1_free_old == 11924, g1_free_old
    g1_new_free = g1_free_old + delta
    struct.pack_into('<H', g1_new, 12, g1_new_free)
    crc = group_desc_crc(b[1024:2048], 1, g1_new)
    struct.pack_into('<H', g1_new, 0x1E, crc)
    b[gd_off(1):gd_off(1) + desc_size] = g1_new
    print('group1 free %d -> %d crc %04x' % (g1_free_old, g1_new_free, crc))

    # superblock free count
    sb_new_free = sb_free_old + delta
    assert sb_free_old == 11929, sb_free_old
    struct.pack_into('<I', b, 1024 + 0x0C, sb_new_free)
    print('sb free %d -> %d' % (sb_free_old, sb_new_free))

    # inodes + data
    for name in ('odex', 'vdex'):
        d = data[name]
        raw = bytearray(d['raw'])
        size = len(d['new'])
        nb = d['new_blocks']
        struct.pack_into('<I', raw, 4, size & 0xFFFFFFFF)
        struct.pack_into('<I', raw, 0x6C, size >> 32)
        struct.pack_into('<I', raw, 0x1C, nb * 8)
        struct.pack_into('<I', raw, 0x74, 0)
        ib = bytearray(60)
        struct.pack_into('<HHHHI', ib, 0, 0xF30A, 1, 4, 0, 0)
        struct.pack_into('<IHHI', ib, 12, 0, nb, 0, d['new_start'])
        raw[0x28:0x64] = ib
        assert len(raw) == inode_size, len(raw)
        b[d['off']:d['off'] + inode_size] = raw
        pad = d['new'] + b'\0' * (nb * bs - len(d['new']))
        b[d['new_start'] * bs:d['new_start'] * bs + nb * bs] = pad

    assert len(b) == os.path.getsize(a.base), 'image grew to %d' % len(b)
    open(a.out, 'wb').write(b)
    print('wrote', a.out, len(b), 'sha256', sha(b))

    # self-check: reread with ext4_tools
    e = ext4_tools.Ext4(a.out)
    for name, ino in (('odex', odex_ino), ('vdex', vdex_ino)):
        d = data[name]
        got = e.read_inode(ino)
        assert got == d['new'], name + ' content mismatch'
        info = e.inode_info(ino)
        assert info['size'] == len(d['new'])
    # allocated count check
    alloc = 0
    for g in range(4):
        dg = gd(g)
        bb = struct.unpack_from('<I', dg, 0)[0]
        buf = e.block(bb)
        for blk in range(g * bpg, min((g + 1) * bpg, blocks_count)):
            if bit_get(buf, blk - g * bpg) == 1:
                alloc += 1
    free = struct.unpack_from('<I', e.sb, 0x0C)[0]
    print('bitmap allocated', alloc, 'expected', blocks_count - free)
    assert alloc == blocks_count - free
    e.close()
    print('IMAGE_OK')


if __name__ == '__main__':
    main()
