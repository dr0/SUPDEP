"""Fetch: download the raw inputs from the addresses in the retrieval manifest and check each downloaded file against it.

    python code/fetch/fetch_inputs.py plan                     # sources, files and bytes; downloads nothing, writes nothing
    python code/fetch/fetch_inputs.py fetch --out DIR [--source S ...] [--month YYYY-MM] [--kind K] [--limit N] [--sleep 1.0]
    python code/fetch/fetch_inputs.py verify --dir DIR [--report CSV]

The retrieval manifest (code/fetch/retrieval_manifest.csv) records, for the files with content that the study downloaded (DATA_DICTIONARY.md says which are listed), the address, retrieval time,
HTTP status where logged, size and sha256. Its rows fall in three classes. `plan` prints the total and the number kept with the hash of the bytes only, and code/reproduce.py checks both (keys release.retrieval_files and release.page_hash_only). README.md gives the count of each class:
  - API answers that also give the sha256 of the content without the request-time stamp (content_sha256);
  - files that carry no stamp (bulk files, files of kind registry_file, Sell2Wales notice pages and some connection tests), so their sha256 of the bytes is the hash of the content;
  - stamped answers (Find a Tender's API pages and Tenders Electronic Daily notice pages) that give the sha256 of the bytes only.
The first two classes are the files that a repeated download can be compared with; fetch skips the form submissions to Sell2Wales among them (method POST in the manifest).

  fetch: every selected row is downloaded into DIR under the file name the manifest records; a file that exists is never
         overwritten. Each row reached ends in DIR/fetch_report.csv (after a stop on HTTP 429 or 503 the rows not yet reached are not in it) as: match (same bytes); content match (only the request-time stamp
         'publishedDate' differs); differs (both hashes given); failed (HTTP status or error); skipped: POST form (the Sell2Wales download-form
         submissions, method POST in the manifest, not replayed). A file already in DIR is not fetched again, and its status starts "exists, "; a status ending "(curl)"
         marks a file downloaded by curl. The sources are live services that revise and withdraw notices, so a later download can differ from ours;
         nothing is replaced silently, and the exit code is 3 when a file differs, 1 when none differs and a download failed, else 0.
  verify: hashes every file under DIR, except fetch_report.csv and verify_report.csv, and looks its bare file name up in the manifest (match, content match, differs,
          not in the manifest). It writes DIR/verify_report.csv, or the --report file, and exits with code 3 when a file differs.
--month takes YYYY-MM; a row is selected when the month appears in its address, file name or note.
Terms of use: README, "Running and rebuilding from source". One request at a time, a pause between requests (--sleep), a
descriptive User-Agent. On HTTP 429 or 503 fetch stops at once, writes the report and exits with code 1
(3 if an earlier file differed). It reports the Retry-After value, except where curl made the request.
Companies House records are not in the manifest, and no shipped script downloads them: a rebuild fetches them from the Companies
House API with its own key."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RETRIEVAL = HERE / "retrieval_manifest.csv"
UA = "supdep-reproduction/1.0 (+https://github.com/dr0/SUPDEP; research reproduction; one request at a time)"
STAMPS = ("publishedDate",)
csv.field_size_limit(1 << 30)


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def content_sha256(data: bytes) -> str | None:
    """sha256 of a JSON answer without its request-time stamp (canonical JSON); None when the bytes are not a JSON object."""
    try:
        o = json.loads(data)
    except (ValueError, UnicodeDecodeError):
        return None
    if not isinstance(o, dict):
        return None
    for k in STAMPS:
        o.pop(k, None)
    return hashlib.sha256(json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()


def rows_of(path: Path = RETRIEVAL) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def manifest_counts(rows: list[dict] | None = None) -> dict:
    """the count and total bytes of the files downloaded, and the counts of the answers kept with the hash of the bytes only
    (no content hash: Find a Tender's API answers and Tenders Electronic Daily notice pages)."""
    rows = rows if rows is not None else rows_of()
    no_c = [r for r in rows if not (r.get("content_sha256") or "").strip()]
    fts = sum(1 for r in no_c if r["source"] == "fts" and r["kind"] == "api_page")
    ted = sum(1 for r in no_c if r["source"] == "ted" and r["kind"] == "notice_page")
    return dict(files=len(rows), hash_only_fts=fts, hash_only_ted=ted, hash_only=fts + ted,
                bytes=sum(int(r["bytes"] or 0) for r in rows))


def select(rows, sources, month, kind, limit):
    if month and not re.fullmatch(r"\d{4}-\d{2}", month):
        raise SystemExit(f"--month takes YYYY-MM (e.g. 2020-08), not {month!r}")
    out = [r for r in rows if (not sources or r["source"] in sources) and (not kind or r["kind"] == kind)
           and (not month or month in r["url"] or month in r["file"] or month in (r.get("note") or ""))]
    return out[:limit] if limit else out


def cmd_plan(a) -> int:
    rows = rows_of()
    by = defaultdict(lambda: [0, 0])
    for r in rows:
        by[(r["source"], r["kind"])][0] += 1
        by[(r["source"], r["kind"])][1] += int(r["bytes"] or 0)
    print(f"  {'source':<18} {'kind':<14} {'files':>7} {'MB':>9}")
    for (s, k), (n, b) in sorted(by.items()):
        print(f"  {s:<18} {k:<14} {n:>7} {b / 1e6:>9.1f}")
    c = manifest_counts(rows)
    print(f"  total {c['files']} files, {c['bytes'] / 1e9:.2f} GB; {c['hash_only']} kept with the hash of the bytes only")
    return 0


def judge(dst: Path, got: str, r: dict) -> str:
    if got == r["sha256"]:
        return "match"
    want_c = (r.get("content_sha256") or "").strip()
    if want_c and content_sha256(dst.read_bytes()) == want_c:
        return "content match"
    return "differs"


def cmd_fetch(a) -> int:
    import requests
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = select(rows_of(), a.source, a.month, a.kind, a.limit)
    rep = []
    s = requests.Session()
    for i, r in enumerate(rows, 1):
        dst = out / (r["file"] or hashlib.sha1(r["url"].encode()).hexdigest())
        name = dst.relative_to(out).as_posix()   # the path under DIR: files of the same name in different folders stay apart
        res = dict(url=r["url"], file=name, recorded_sha256=r["sha256"], fetched_sha256="", status="", http_status="", bytes="")
        if (r.get("method") or "GET").upper() == "POST":
            res["status"] = "skipped: POST form (see the manifest's post_form)"
            rep.append(res)
            print(f"[{i}/{len(rows)}] {res['status']:<10} {name}", flush=True)
            continue
        if dst.exists():
            got = sha256(dst)
            res.update(status="exists, " + judge(dst, got, r), fetched_sha256=got)
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)   # the manifest's path can hold a folder
            try:
                resp = s.get(r["url"], headers={"User-Agent": UA}, timeout=600)
                res["http_status"] = resp.status_code
                if resp.status_code in (429, 503):
                    res["status"] = f"failed: HTTP {resp.status_code}, Retry-After {resp.headers.get('Retry-After', '')}; stopped"
                    rep.append(res)
                    break
                if resp.status_code != 200:
                    res["status"] = f"failed: HTTP {resp.status_code}"
                else:
                    with open(dst, "xb") as fh:          # never overwrite
                        fh.write(resp.content)
                    got = sha256(dst)
                    res.update(fetched_sha256=got, bytes=dst.stat().st_size, status=judge(dst, got, r))
            except requests.exceptions.SSLError:
                # some hosts serve a certificate chain Python's bundle does not complete; curl uses the operating system's store
                tmp = dst.with_name(dst.name + ".part")   # curl writes the body before the status is known
                try:
                    p = subprocess.run(["curl", "-s", "-S", "-L", "--max-time", "600", "-A", UA, "-o", str(tmp), "-w", "%{http_code}", r["url"]],
                                       capture_output=True, text=True)
                    res["http_status"] = p.stdout.strip()
                    if p.returncode == 0 and res["http_status"] == "200" and tmp.exists():
                        tmp.replace(dst)
                        got = sha256(dst)
                        res.update(fetched_sha256=got, bytes=dst.stat().st_size, status=judge(dst, got, r) + " (curl)")
                    else:
                        res["status"] = f"failed: curl rc {p.returncode}, HTTP {res['http_status']}: {p.stderr.strip()[:120]}"
                except Exception as e:   # curl not installed, or the downloaded file could not be moved into place
                    res["status"] = f"failed: curl: {type(e).__name__}: {str(e)[:120]}"
                finally:
                    tmp.unlink(missing_ok=True)
                if res["http_status"] in ("429", "503"):
                    res["status"] = f"failed: HTTP {res['http_status']} (curl); stopped"
                    rep.append(res)
                    break
            except Exception as e:
                res["status"] = f"failed: {type(e).__name__}: {str(e)[:120]}"
            time.sleep(a.sleep)
        rep.append(res)
        print(f"[{i}/{len(rows)}] {res['status']:<10} {name}", flush=True)
    rp = out / "fetch_report.csv"
    with open(rp, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rep[0]) if rep else ["url"], lineterminator="\n")
        w.writeheader()
        w.writerows(rep)
    print(json.dumps(dict(selected=len(rows), report=str(rp), **Counter(r["status"].split(":")[0] for r in rep))))
    return 3 if any("differs" in r["status"] for r in rep) else (1 if any(r["status"].startswith("failed") for r in rep) else 0)


def cmd_verify(a) -> int:
    known, content = defaultdict(set), defaultdict(set)
    for r in rows_of():
        name = Path((r.get("file") or "").replace("\\", "/")).name
        if name and r.get("sha256"):
            known[name].add(r["sha256"])
        if name and (r.get("content_sha256") or "").strip():
            content[name].add(r["content_sha256"].strip())
    rep = []
    for p in sorted(Path(a.dir).rglob("*")):
        if not p.is_file() or p.name in ("fetch_report.csv", "verify_report.csv"):
            continue
        got, want = sha256(p), known.get(p.name)
        if not want:
            st = "not in the manifest"
        elif got in want:
            st = "match"
        elif content.get(p.name) and content_sha256(p.read_bytes()) in content[p.name]:
            st = "content match"
        else:
            st = "differs"
        rep.append(dict(file=str(p), sha256=got, status=st, recorded=";".join(sorted(want or []))))
    rp = Path(a.report) if a.report else Path(a.dir) / "verify_report.csv"
    with open(rp, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "sha256", "status", "recorded"], lineterminator="\n")
        w.writeheader()
        w.writerows(rep)
    c = Counter(r["status"] for r in rep)
    print(json.dumps(dict(files=len(rep), report=str(rp), **c)))
    return 3 if c.get("differs") else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("plan")
    f = sp.add_parser("fetch")
    f.add_argument("--out", required=True)
    f.add_argument("--source", nargs="*")
    f.add_argument("--month")
    f.add_argument("--kind")
    f.add_argument("--limit", type=int)
    f.add_argument("--sleep", type=float, default=1.0)
    v = sp.add_parser("verify")
    v.add_argument("--dir", required=True)
    v.add_argument("--report")
    a = ap.parse_args(argv)
    return {"plan": cmd_plan, "fetch": cmd_fetch, "verify": cmd_verify}[a.cmd](a)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    raise SystemExit(main())
