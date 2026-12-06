#!/usr/bin/env python3
"""Log inotify open events under one or more directories. Linux only.

Start this, run a replicate, then stop it. The log is the verified open list.
"""

from __future__ import annotations

import ctypes
import os
import select
import struct
import sys
from pathlib import Path

IN_OPEN = 0x00000020
EVENT = struct.Struct("iIII")
libc = ctypes.CDLL("libc.so.6", use_errno=True)
libc.inotify_init1.argtypes = [ctypes.c_int]
libc.inotify_init1.restype = ctypes.c_int
libc.inotify_add_watch.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_uint32]
libc.inotify_add_watch.restype = ctypes.c_int


def main() -> int:
    if len(sys.argv) < 3:
        print("usage: watch_opens.py LOG roots...", file=sys.stderr)
        return 2
    log_path = Path(sys.argv[1])
    roots = [Path(arg) for arg in sys.argv[2:]]
    fd = libc.inotify_init1(0)
    if fd < 0:
        raise OSError(ctypes.get_errno(), "inotify_init1")
    names: dict[int, Path] = {}
    for root in roots:
        for dirpath, dirnames, _ in os.walk(root):
            dirnames[:] = [name for name in dirnames if name not in {".git", ".pytest_cache"}]
            watch = libc.inotify_add_watch(fd, dirpath.encode(), IN_OPEN)
            if watch >= 0:
                names[watch] = Path(dirpath)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("w", encoding="utf-8") as log:
        log.write("# inotify IN_OPEN\n")
        log.flush()
        while True:
            ready, _, _ = select.select([fd], [], [], 1.0)
            if not ready:
                continue
            raw = os.read(fd, 4096)
            offset = 0
            while offset < len(raw):
                wd, mask, _cookie, name_len = EVENT.unpack_from(raw, offset)
                offset += EVENT.size
                name = raw[offset : offset + name_len].split(b"\x00", 1)[0].decode(errors="replace")
                offset += name_len
                base = names.get(wd)
                if base is None or not name:
                    continue
                log.write(f"{base / name}\n")
                log.flush()


if __name__ == "__main__":
    raise SystemExit(main())
