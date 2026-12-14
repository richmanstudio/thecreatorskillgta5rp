#!/usr/bin/env python3
"""Inspect and optionally extract a reviewed ZIP to a new quarantine directory."""
import argparse
import json
import re
import shutil
import stat
import zipfile
from pathlib import Path, PurePosixPath

def inspect(z, max_bytes, max_files):
    entries = z.infolist()
    if len(entries) > max_files or sum(i.file_size for i in entries) > max_bytes:
        raise ValueError("archive exceeds file or uncompressed size budget")
    paths = {}
    reserved = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)", re.I)
    for i in entries:
        # ZipInfo normalizes backslashes on Windows and truncates NUL names.
        name = i.orig_filename
        if name != i.filename:
            raise ValueError(f"normalized unsafe archive path: {name!r}")
        path = PurePosixPath(name)
        raw_parts = name.rstrip("/").split("/")
        if not name or path.is_absolute() or chr(92) in name or any(x in ("", ".", "..") for x in raw_parts):
            raise ValueError(f"unsafe path: {name!r}")
        if any(":" in x or x.endswith((".", " ")) or reserved.match(x) or any(ord(c) < 32 for c in x) for x in raw_parts):
            raise ValueError(f"unsafe platform path: {name!r}")
        mode = (i.external_attr >> 16) & 0xFFFF
        kind = stat.S_IFMT(mode)
        if kind not in (0, stat.S_IFREG, stat.S_IFDIR) or i.flag_bits & 1:
            raise ValueError(f"unsupported special/encrypted entry: {name!r}")
        key = "/".join(x.casefold() for x in raw_parts)
        if key in paths:
            raise ValueError(f"duplicate/case-colliding path: {name!r}")
        paths[key] = i.is_dir()
    for path in paths:
        parts = path.split("/")
        for n in range(1, len(parts)):
            parent = "/".join(parts[:n])
            if parent in paths and not paths[parent]:
                raise ValueError(f"file used as directory: {parent}")
    return entries

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive", type=Path)
    p.add_argument("--extract", type=Path, help="new directory only; no execution")
    p.add_argument("--max-mib", type=int, default=1024)
    p.add_argument("--max-files", type=int, default=20000)
    a = p.parse_args()
    if not 1 <= a.max_mib <= 8192 or not 1 <= a.max_files <= 100000:
        p.error("invalid limits")
    try:
        with zipfile.ZipFile(a.archive) as z:
            entries = inspect(z, a.max_mib * 1024 * 1024, a.max_files)
            print(json.dumps({"files": len(entries), "uncompressed_bytes": sum(i.file_size for i in entries), "sample": [i.filename for i in entries[:30]], "status": "paths validated; contents NOT security-reviewed"}, ensure_ascii=True))
            if a.extract:
                dest = a.extract.absolute()
                if not dest.parent.is_dir() or dest.exists() or dest.is_symlink():
                    raise ValueError("extraction target must be absent in an existing quarantine parent")
                dest.mkdir()
                try:
                    for i in entries:
                        target = dest.joinpath(*PurePosixPath(i.filename).parts)
                        if i.is_dir():
                            target.mkdir(parents=True, exist_ok=True)
                        else:
                            target.parent.mkdir(parents=True, exist_ok=True)
                            with z.open(i) as src, target.open("xb") as out:
                                shutil.copyfileobj(src, out, length=1024 * 1024)
                except Exception:
                    print("Extraction incomplete; quarantine must not be used.")
                    raise
                print("Extracted to quarantine; review before execution.")
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as e:
        print(f"ERROR: {e}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
