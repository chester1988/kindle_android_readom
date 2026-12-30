#!/usr/bin/env python3
"""Build helper + Readom.sh for the UI-patched system image (ui-odex-patch.py output).

Base = currently deployed Readom-rebuilt.sh (kernel lid-fix build), so the new
kernel payload is preserved; only the system SHA-256 (hex + raw digest) in the
embedded helper and the helper SHA-256 constant in the script are updated.
"""
import base64
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")
OLD_SYS = "1491ef75d33d3bb2d8a305700a7dba47c79512839b9aa7d483a9d204ef2591d0"
NEW_IMG = os.path.join(WORK, "system-ui.img")
IN_SH = os.path.join(WORK, "gha-kernel", "Readom-rebuilt.sh")
OUT_HELPER = os.path.join(WORK, "helpers-ui.bin")
OUT_SH = os.path.join(WORK, "Readom-ui.sh")
MARKER = b"__PW3_FIRST_KERNEL_HELPER_BASE64__"


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def split_script(sh):
    i = sh.find(MARKER)
    j = sh.find(MARKER, i + 1)
    nl = sh.find(b"\n", j + len(MARKER))
    assert i >= 0 and j > i and nl > 0
    head = sh[:nl + 1]
    lines = sh[nl + 1:].split(b"\n")
    end = 0
    for idx, ln in enumerate(lines):
        s = ln.strip()
        if not s or not all(c in b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=" for c in s):
            end = idx
            break
    assert end > 0
    helper = base64.b64decode(b"".join(lines[:end]))
    tail = b"\n".join(lines[end:])
    return head, helper, tail


def main():
    new_sha = sha256(open(NEW_IMG, "rb").read())
    assert new_sha != OLD_SYS
    print("new system.img SHA-256:", new_sha)

    head, helper, tail = split_script(open(IN_SH, "rb").read())
    old_helper_sha = sha256(helper)
    print("base helper SHA-256:", old_helper_sha, len(helper), "tail:", repr(tail[:40]))
    assert head.count(old_helper_sha.encode()) == 1
    assert helper.count(OLD_SYS.encode()) == 1
    assert helper.count(bytes.fromhex(OLD_SYS)) == 1

    nh = helper.replace(OLD_SYS.encode(), new_sha.encode())
    nh = nh.replace(bytes.fromhex(OLD_SYS), bytes.fromhex(new_sha))
    assert len(nh) == len(helper)
    new_helper_sha = sha256(nh)
    open(OUT_HELPER, "wb").write(nh)
    print("helper SHA-256:", new_helper_sha)

    nhead = head.replace(old_helper_sha.encode(), new_helper_sha.encode())
    b64 = base64.b64encode(nh)
    wrapped = b"\n".join(b64[k:k + 76] for k in range(0, len(b64), 76)) + b"\n"
    out = nhead + wrapped + tail
    open(OUT_SH, "wb").write(out)
    print("Readom-ui.sh:", len(out), "bytes SHA-256:", sha256(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
