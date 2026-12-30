# -*- coding: utf-8 -*-
"""Deploy the tested 25-cell grid system image and Readom.sh to the Kindle USB drive.
源: backup/kindle-ui-v2/{system.img, Readom.sh, state}
目标: G:/android/system.img, G:/documents/Readom.sh, G:/android/state
只写盘 + 回读校验，不做其他事。
"""
import hashlib
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "backup" / "kindle-ui-v2"
G = Path("G:/")
DST_IMG = G / "android" / "system.img"
DST_SH = G / "documents" / "Readom.sh"
DST_STATE = G / "android" / "state"

EXPECT = {
    SRC / "system.img": "2de946a2e5f2a9363f218c4c5bc1c96ec6c365dc97173eab756176bf15859b13",
    SRC / "Readom.sh": "29bd7334da909fe83501728103004b988a3b3f7eb66c65616a1545d1e9b7b0f3",
}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    for p, want in EXPECT.items():
        got = sha256(p)
        if got != want:
            print("SRC MISMATCH", p, got)
            return 1
        print("SRC OK", p.name, got)

    if not G.exists() or not (G / "android").exists():
        print("NO_G_DRIVE")
        return 2

    t0 = time.time()
    print("writing system.img ...")
    tmp = G / "android" / "system.img.new"
    shutil.copyfile(SRC / "system.img", tmp)
    tmp.replace(DST_IMG)
    print("  done %.0fs" % (time.time() - t0))

    tmp = G / "documents" / "Readom.sh.new"
    shutil.copyfile(SRC / "Readom.sh", tmp)
    tmp.replace(DST_SH)
    print("  sh done %.0fs" % (time.time() - t0))

    tmp = G / "android" / "state.new"
    shutil.copyfile(SRC / "state", tmp)
    tmp.replace(DST_STATE)
    print("  state done %.0fs" % (time.time() - t0))

    ok = True
    for dst, want in ((DST_IMG, EXPECT[SRC / "system.img"]), (DST_SH, EXPECT[SRC / "Readom.sh"])):
        got = sha256(dst)
        print("VERIFY", dst, got, "OK" if got == want else "MISMATCH")
        ok &= got == want
    print("STATE:")
    print(DST_STATE.read_text(encoding="utf-8", errors="replace").strip())
    print("ROLLBACK_OK" if ok else "ROLLBACK_FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
