#!/usr/bin/env python3
"""Validate ZIP integrity and reject unsafe archive paths."""
import argparse,zipfile
from pathlib import Path,PurePosixPath
def inspect(path):
    issues=[]
    with zipfile.ZipFile(path) as zf:
        bad=zf.testzip()
        if bad: issues.append(f"Corrupt archive member: {bad}")
        names=zf.namelist()
        if not names: issues.append("Archive is empty.")
        for name in names:
            p=PurePosixPath(name)
            if p.is_absolute() or ".." in p.parts or "\\" in name: issues.append(f"Unsafe archive path: {name}")
        if "manifest.json" not in names: issues.append("manifest.json is missing.")
        if "DELIVERY_README.md" not in names: issues.append("DELIVERY_README.md is missing.")
    return names,issues
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("files",nargs="+",type=Path); args=ap.parse_args(); failed=False
    for p in args.files:
        try:
            names,issues=inspect(p); failed|=bool(issues); print(f"{'FAIL' if issues else 'PASS'} {p}: {len(names)} archive entries")
            for issue in issues: print("  - "+issue)
        except Exception as exc: failed=True; print(f"FAIL {p}: {type(exc).__name__}: {exc}")
    raise SystemExit(1 if failed else 0)
if __name__=="__main__": main()
