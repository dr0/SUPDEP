"""Check every file of the repository against MANIFEST.sha256 ("<sha256>  <path>" lines), and that no file is missing from it.

    python code/checks/verify_manifest.py

Offline; writes nothing. Exit code 0 when every listed file has its recorded hash and every file (other than MANIFEST.sha256 itself, the
.git folder and the files of the environment folder .venv/ that the README's Environment section creates in the repository's root) is
listed. Exit code 1 otherwise, and when the manifest lists no file. It prints the counts, how many files of .venv/ it skipped, and at most 20 paths that differ or are missing and at most 20 that are not listed."""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main() -> int:
    listed = {}
    for ln in (ROOT / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, p = ln.split("  ", 1)
            listed[p] = h
    bad = [p for p, h in listed.items() if not (ROOT / p).is_file() or sha256(ROOT / p) != h]
    present = {q.relative_to(ROOT).as_posix() for q in ROOT.rglob("*") if q.is_file() and ".git" not in q.relative_to(ROOT).parts[:1]}
    venv = {p for p in present - set(listed) if p.split("/", 1)[0] == ".venv"}   # the environment the README creates (.gitignore lists it)
    unlisted = sorted(present - set(listed) - {"MANIFEST.sha256"} - venv)
    print(f"{len(listed)} files listed, {len(listed) - len(bad)} match, {len(bad)} differ or are missing, {len(unlisted)} not listed")
    print(f"{len(venv)} files of the environment folder .venv/ skipped")
    for p in bad[:20]:
        print("  differs or missing:", p)
    for p in unlisted[:20]:
        print("  not listed:", p)
    return 1 if (bad or unlisted or not listed) else 0


if __name__ == "__main__":
    sys.exit(main())
