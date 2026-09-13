#!/usr/bin/env python3
"""Additively register on-disk PDFs that are missing from manifest.jsonl.

Why this exists instead of `build_manifest.py`: that script rebuilds the manifest
from the PDFs *currently on disk* and overwrites the file, so running it while the
local cache is incomplete silently drops every entry whose PDF has not been
fetched yet. After merging github/main this machine holds 373 of 1297 PDFs, so a
rebuild would have destroyed 982 records of the source-of-truth manifest.

This script only ADDS rows for stems absent from the manifest; existing rows are
copied through byte-for-byte identically to how build_manifest.py serialises them.
Row construction reuses build_manifest's own helpers so the schema cannot drift.

    python3 scripts/register_new_papers.py [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_manifest as bm  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true",
                    help="report what would be added, write nothing")
    ap.add_argument("--no-titles", action="store_true",
                    help="skip PDF title extraction (much faster)")
    args = ap.parse_args()

    if not os.path.isdir(bm.PAPERS_DIR):
        print(f"error: {bm.PAPERS_DIR} not found -- run from the repo root", file=sys.stderr)
        return 2

    existing = bm.load_existing()
    disk = sorted(f[:-4] for f in os.listdir(bm.PAPERS_DIR)
                  if f.endswith(".pdf") and not f.startswith("._"))
    missing = [s for s in disk if s not in existing]

    print(f"manifest: {len(existing)} entries;  on disk: {len(disk)} pdfs")
    print(f"to register: {len(missing)};  manifest entries with no local pdf: "
          f"{len(set(existing) - set(disk))} (fetch with fetch_papers.py, never rebuild)")
    if not missing:
        return 0

    added = []
    for i, stem in enumerate(missing, 1):
        path = os.path.join(bm.PAPERS_DIR, stem + ".pdf")
        access, arxiv_id, acl_id = bm.classify(stem)
        row = {
            "stem": stem,
            "title": "" if args.no_titles else bm.pdf_title(path),
            "arxiv": arxiv_id,
            "acl": acl_id,
            "doi": None,
            "access": access,
            "url": bm.canonical_url(access, arxiv_id, acl_id),
            "sha256": bm.sha256(path),
            "bytes": os.path.getsize(path),
        }
        added.append(row)
        print(f"  + [{access:7s}] {stem}")
        if i % 20 == 0:
            print(f"  ... {i}/{len(missing)}", file=sys.stderr)

    if args.dry_run:
        print("dry-run: manifest not written")
        return 0

    merged = dict(existing)
    for row in added:
        merged[row["stem"]] = row
    with open(bm.MANIFEST, "w", encoding="utf-8") as fh:
        for stem in sorted(merged):
            fh.write(json.dumps(merged[stem], ensure_ascii=False, sort_keys=True) + "\n")

    by_access: dict[str, int] = {}
    for row in merged.values():
        by_access[row.get("access") or "unknown"] = by_access.get(row.get("access") or "unknown", 0) + 1
    print(f"wrote {bm.MANIFEST}: {len(merged)} entries (+{len(added)})")
    for k in sorted(by_access):
        print(f"  {k:8s} {by_access[k]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
