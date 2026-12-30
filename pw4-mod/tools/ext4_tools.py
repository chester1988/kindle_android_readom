#!/usr/bin/env python3
"""Minimal read/in-place-overwrite ext4 accessor (no metadata changes).

Only supports extents, files whose size does not change, and 64-bit feature as
needed. All writes go to existing data blocks of the target inode.
"""
import struct

EXT4_MAGIC = 0xEF53
EXTENT_MAGIC = 0xF30A
INCOMPAT_EXTENTS = 0x00040
INCOMPAT_64BIT = 0x00080
INCOMPAT_FLEX_BG = 0x00200


class Ext4:
    def __init__(self, path, writable=False):
        self.f = open(path, "r+b" if writable else "rb")
        self.f.seek(1024)
        sb = self.f.read(1024)
        magic = struct.unpack_from("<H", sb, 0x38)[0]
        if magic != EXT4_MAGIC:
            raise ValueError("not ext4 (magic=0x%x)" % magic)
        self.inodes_count = struct.unpack_from("<I", sb, 0x00)[0]
        self.blocks_count_lo = struct.unpack_from("<I", sb, 0x04)[0]
        self.blocks_count_hi = struct.unpack_from("<I", sb, 0x150)[0] if len(sb) > 0x154 else 0
        self.log_block_size = struct.unpack_from("<I", sb, 0x18)[0]
        self.bs = 1024 << self.log_block_size
        self.blocks_per_group = struct.unpack_from("<I", sb, 0x20)[0]
        self.inodes_per_group = struct.unpack_from("<I", sb, 0x28)[0]
        self.first_data_block = struct.unpack_from("<I", sb, 0x14)[0]
        self.inode_size = struct.unpack_from("<H", sb, 0x58)[0]
        self.incompat = struct.unpack_from("<I", sb, 0x60)[0]
        self.desc_size = struct.unpack_from("<H", sb, 0xFE)[0] or 32
        self.gdt_block = self.first_data_block + 1
        if self.bs == 1024:
            self.gdt_block = 2
        self.groups = (self.inodes_count + self.inodes_per_group - 1) // self.inodes_per_group
        self.sb = sb
        assert self.incompat & INCOMPAT_EXTENTS, "needs extent support"

    def block(self, n):
        self.f.seek(n * self.bs)
        return self.f.read(self.bs)

    def gdt(self, group):
        # group descriptors stored contiguously starting at gdt_block
        self.f.seek(self.gdt_block * self.bs + group * self.desc_size)
        d = self.f.read(self.desc_size)
        inode_table_lo = struct.unpack_from("<I", d, 8)[0]
        inode_table_hi = struct.unpack_from("<I", d, 0x28)[0] if self.incompat & INCOMPAT_64BIT and self.desc_size >= 0x30 else 0
        return inode_table_lo | (inode_table_hi << 32)

    def inode_raw(self, num):
        if num < 1 or num > self.inodes_count:
            raise ValueError("bad inode %d" % num)
        g = (num - 1) // self.inodes_per_group
        idx = (num - 1) % self.inodes_per_group
        tbl = self.gdt(g)
        off = tbl * self.bs + idx * self.inode_size
        self.f.seek(off)
        return self.f.read(self.inode_size)

    def inode_info(self, num):
        raw = self.inode_raw(num)
        mode = struct.unpack_from("<H", raw, 0)[0]
        size_lo = struct.unpack_from("<I", raw, 4)[0]
        size_hi = struct.unpack_from("<I", raw, 0x6C)[0] if self.inode_size >= 0x80 else 0
        flags = struct.unpack_from("<I", raw, 0x20)[0]
        return {
            "num": num,
            "mode": mode,
            "is_dir": (mode & 0xF000) == 0x4000,
            "is_reg": (mode & 0xF000) == 0x8000,
            "size": size_lo | (size_hi << 32),
            "flags": flags,
            "i_block": raw[0x28:0x58],
        }

    def extents(self, info):
        """Return logical->physical block map (logical block count)."""
        result = {}
        ib = info["i_block"]

        def walk(buf, base_logical):
            if len(buf) < 12 or struct.unpack_from("<H", buf, 0)[0] != EXTENT_MAGIC:
                raise ValueError("bad extent header")
            entries, _max, depth = struct.unpack_from("<HHH", buf, 2)
            for i in range(entries):
                off = 12 + i * 12
                if depth == 0:
                    ee_block, ee_len, ee_start_hi, ee_start_lo = struct.unpack_from("<IHHI", buf, off)
                    phys = ee_start_lo | (ee_start_hi << 32)
                    # unwritten extents (ee_len > 32768) still have valid physical blocks
                    n = ee_len & 0x7FFF
                    for j in range(n):
                        result[base_logical + ee_block + j] = phys + j
                else:
                    ei_block, ei_leaf_lo, ei_leaf_hi, _ = struct.unpack_from("<IIHH", buf, off)
                    leaf = ei_leaf_lo | (ei_leaf_hi << 32)
                    walk(self.block(leaf), base_logical + ei_block)

        walk(ib, 0)
        return result

    def read_inode(self, num):
        info = self.inode_info(num)
        emap = self.extents(info)
        out = bytearray()
        nblocks = (info["size"] + self.bs - 1) // self.bs
        for lb in range(nblocks):
            pb = emap.get(lb)
            if pb is None:
                out.extend(b"\0" * self.bs)
            else:
                out.extend(self.block(pb))
        return bytes(out[:info["size"]])

    def overwrite_inode(self, num, data):
        """Overwrite file content in place; len(data) must equal file size."""
        info = self.inode_info(num)
        if len(data) != info["size"]:
            raise ValueError("size mismatch: new=%d old=%d" % (len(data), info["size"]))
        emap = self.extents(info)
        nblocks = (info["size"] + self.bs - 1) // self.bs
        for lb in range(nblocks):
            pb = emap.get(lb)
            if pb is None:
                raise ValueError("sparse hole at logical block %d" % lb)
            chunk = data[lb * self.bs:(lb + 1) * self.bs]
            if len(chunk) < self.bs:
                old = self.block(pb)
                chunk = chunk + old[len(chunk):]
            self.f.seek(pb * self.bs)
            self.f.write(chunk)
        self.f.flush()

    def find(self, path):
        """Return inode number for absolute path under image root."""
        parts = [p for p in path.split("/") if p]
        cur = 2  # root dir inode
        for part in parts:
            cur = self.dir_lookup(cur, part)
        return cur

    def dir_lookup(self, dir_inode, name):
        data = self.read_inode(dir_inode)
        pos = 0
        while pos + 8 <= len(data):
            ino, rec_len, name_len, _ft = struct.unpack_from("<IHBB", data, pos)
            if rec_len < 8 or pos + rec_len > len(data):
                break
            if ino and data[pos + 8:pos + 8 + name_len].decode("utf-8", "replace") == name:
                return ino
            pos += rec_len
        raise KeyError(name)

    def list_dir(self, dir_inode):
        data = self.read_inode(dir_inode)
        out = []
        pos = 0
        while pos + 8 <= len(data):
            ino, rec_len, name_len, ft = struct.unpack_from("<IHBB", data, pos)
            if rec_len < 8 or pos + rec_len > len(data):
                break
            if ino:
                out.append((data[pos + 8:pos + 8 + name_len].decode("utf-8", "replace"), ino, ft))
            pos += rec_len
        return out

    def close(self):
        self.f.close()
