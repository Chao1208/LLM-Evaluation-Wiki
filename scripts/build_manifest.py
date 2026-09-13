#!/usr/bin/env python3
"""Build raw/papers/manifest.jsonl from the PDFs currently on disk.

The manifest is the source of truth for the paper corpus; the PDFs themselves
are a local cache (see scripts/fetch_papers.py). Run from the repo root:

    python3 scripts/build_manifest.py            # rebuild, preserving curated fields
    python3 scripts/build_manifest.py --report    # also print a mismatch report

Access classes
--------------
arxiv    filename starts with an arXiv id -> re-fetchable from arxiv.org
acl      filename starts with an ACL Anthology id -> re-fetchable from aclanthology.org
unknown  provenance not machine-derivable; these stay tracked in git-LFS because
         we cannot prove we could get them back. Promote to `open` by hand only
         after confirming a stable public URL.

Curated fields (title, doi, url, access, note) are preserved across rebuilds:
whatever a human put there wins over what this script infers.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

PAPERS_DIR = os.path.join("raw", "papers")
MANIFEST = os.path.join(PAPERS_DIR, "manifest.jsonl")

RX_ARXIV = re.compile(r"^(\d{4}\.\d{4,5})(v\d+)?")
# ACL Anthology ids look like 2023.acl-long.870 / 2024.cl-3.1 / 2024.wmt-1.3 --
# i.e. YYYY.<venue>[-<part>]*.<number>. The trailing \.\d+ and the boundary group
# are what stop the pattern from swallowing a descriptive slug appended to the id
# (which produced 404 URLs like /2024.cl-3.1-analyzing-dataset-....pdf).
RX_ACL = re.compile(
    r"^(\d{4}\.(?:acl|emnlp|naacl|findings|wmt|cl|lrec|eacl|tacl|coling|semeval|conll)"
    r"(?:-[a-z0-9]+)*\.\d+)(?:[-.]|$)"
)
# fields a human may edit that must survive a rebuild
# title_source is set by enrich_arxiv_titles.py; without it here, a rebuild would
# silently downgrade an authoritative arXiv title back to a PDF-scraped guess.
CURATED = ("title", "title_source", "doi", "url", "access", "note")


def sha256(path: str, buf: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while chunk := fh.read(buf):
            h.update(chunk)
    return h.hexdigest()


def pdf_title(path: str) -> str:
    """Title from PDF metadata, else the first plausible line of page 1.

    Used only to flag filename/content mismatches, never as authoritative
    metadata -- publisher PDFs routinely carry junk Title fields.
    """
    try:
        out = subprocess.run(
            ["pdfinfo", path], capture_output=True, text=True, timeout=20
        ).stdout
        for line in out.splitlines():
            if line.startswith("Title:"):
                t = line.split(":", 1)[1].strip()
                if len(t) > 8 and not t.lower().endswith(".dvi"):
                    return t
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        txt = subprocess.run(
            ["pdftotext", "-f", "1", "-l", "1", path, "-"],
            capture_output=True, text=True, timeout=30,
        ).stdout
        for line in txt.splitlines():
            s = line.strip()
            # skip journal furniture and arXiv stamps
            if len(s) < 15 or s.lower().startswith(("arxiv:", "doi", "http", "www")):
                continue
            return s
    except (OSError, subprocess.SubprocessError):
        pass
    return ""


def classify(stem: str) -> tuple[str, str | None, str | None]:
    """-> (access, arxiv_id, acl_id)"""
    m = RX_ARXIV.match(stem)
    if m:
        return "arxiv", m.group(1), None
    m = RX_ACL.match(stem)
    if m:
        return "acl", None, m.group(1).rstrip(".-")
    return "unknown", None, None


def canonical_url(access: str, arxiv_id: str | None, acl_id: str | None) -> str | None:
    if access == "arxiv":
        return f"https://arxiv.org/pdf/{arxiv_id}"
    if access == "acl":
        return f"https://aclanthology.org/{acl_id}.pdf"
    return None


def load_existing() -> dict[str, dict]:
    if not os.path.exists(MANIFEST):
        return {}
    rows = {}
    with open(MANIFEST, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                r = json.loads(line)
                rows[r["stem"]] = r
    return rows


def token_overlap(stem: str, title: str) -> float:
    """Crude filename-vs-title agreement in [0,1]. Low values want human eyes."""
    if not title:
        return -1.0
    stop = {"the", "of", "and", "for", "with", "from", "using", "via", "under",
            "into", "that", "are", "not", "aaai", "arxiv", "pdf"}
    def toks(s):
        return {t for t in re.split(r"[^a-z0-9]+", s.lower())
                if len(t) > 3 and t not in stop and not t.isdigit()}
    a, b = toks(stem), toks(title)
    if not a or not b:
        return -1.0
    return len(a & b) / min(len(a), len(b))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true",
                    help="print a filename/content mismatch report")
    ap.add_argument("--no-titles", action="store_true",
                    help="skip PDF title extraction (much faster)")
    args = ap.parse_args()

    if not os.path.isdir(PAPERS_DIR):
        print(f"error: {PAPERS_DIR} not found -- run from the repo root", file=sys.stderr)
        return 2

    existing = load_existing()
    pdfs = sorted(f for f in os.listdir(PAPERS_DIR) if f.endswith(".pdf"))
    rows, suspect = [], []

    for i, fn in enumerate(pdfs, 1):
        stem = fn[:-4]
        path = os.path.join(PAPERS_DIR, fn)
        prev = existing.get(stem, {})
        access, arxiv_id, acl_id = classify(stem)

        title = prev.get("title") or ("" if args.no_titles else pdf_title(path))
        row = {
            "stem": stem,
            "title": title,
            "arxiv": arxiv_id,
            "acl": acl_id,
            "doi": prev.get("doi"),
            # a human-set access class always wins over the inferred one
            "access": prev.get("access") or access,
            "url": prev.get("url") or canonical_url(access, arxiv_id, acl_id),
            "sha256": sha256(path),
            "bytes": os.path.getsize(path),
        }
        # carry over any remaining curated field verbatim (title_source, note, ...)
        for k in CURATED:
            if k not in row and prev.get(k):
                row[k] = prev[k]
        rows.append(row)

        if args.report and not args.no_titles:
            ov = token_overlap(stem, title)
            if 0.0 <= ov < 0.25:
                suspect.append((ov, stem, title))
        if i % 100 == 0:
            print(f"  ... {i}/{len(pdfs)}", file=sys.stderr)

    with open(MANIFEST, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")

    by_access: dict[str, int] = {}
    for r in rows:
        by_access[r["access"]] = by_access.get(r["access"], 0) + 1
    print(f"wrote {MANIFEST}: {len(rows)} entries")
    for k in sorted(by_access):
        print(f"  {k:8s} {by_access[k]}")

    if suspect:
        print(f"\n{len(suspect)} entries where filename and PDF title barely overlap")
        print("(verify these by hand -- this is how mislabeled downloads surface):")
        for ov, stem, title in sorted(suspect)[:60]:
            print(f"  [{ov:.2f}] {stem}\n         title: {title[:95]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


