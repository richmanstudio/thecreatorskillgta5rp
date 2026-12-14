#!/usr/bin/env python3
"""Download a preapproved HTTPS archive into quarantine; verify exact SHA256. No execution/extraction."""
import argparse
import hashlib
import os
import re
import tempfile
import urllib.request
from urllib.parse import urlparse
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("url")
    p.add_argument("sha256")
    p.add_argument("destination", type=Path)
    p.add_argument("--allow-host", action="append", required=True, help="exact reviewed HTTPS host, including any expected redirects")
    p.add_argument("--max-mib", type=int, default=512)
    a = p.parse_args()
    if not re.fullmatch(r"[0-9a-fA-F]{64}", a.sha256) or not 1 <= a.max_mib <= 4096:
        p.error("invalid digest or size limit")
    hosts = {h.lower() for h in a.allow_host}
    def validate(url):
        u = urlparse(url)
        if u.scheme != "https" or u.hostname not in hosts or u.username or u.password or u.port not in (None, 443):
            raise ValueError("unapproved HTTPS source or redirect")
    class Guard(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            validate(newurl)
            return super().redirect_request(req, fp, code, msg, headers, newurl)
    validate(a.url)
    dest = a.destination.absolute()
    if dest.exists() or dest.is_symlink() or not dest.parent.is_dir():
        p.error("destination must be absent in an existing quarantine directory")
    opener = urllib.request.build_opener(Guard())
    digest = hashlib.sha256()
    temp = None
    try:
        with opener.open(a.url, timeout=30) as response:
            validate(response.geturl())
            with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as handle:
                temp = Path(handle.name)
                total = 0
                while chunk := response.read(1024 * 1024):
                    total += len(chunk)
                    if total > a.max_mib * 1024 * 1024:
                        raise ValueError("download exceeds size limit")
                    digest.update(chunk)
                    handle.write(chunk)
        if digest.hexdigest() != a.sha256.lower():
            raise ValueError("SHA256 mismatch")
        os.link(temp, dest)
        print(f"Verified SHA256: {dest}; inspect in quarantine before use.")
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)

if __name__ == "__main__":
    main()
