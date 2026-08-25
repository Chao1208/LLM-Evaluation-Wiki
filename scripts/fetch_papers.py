#!/usr/bin/env python3
"""Populate raw/papers/ from raw/papers/manifest.jsonl.

The PDFs are a local cache, not repo content. Fresh clone:

    python3 scripts/fetch_papers.py              # fetch everything missing
    python3 scripts/fetch_papers.py --verify     # also re-hash what is already there
    python3 scripts/fetch_papers.py --stem foo   # one paper

Exit status is non-zero if anything could not be fetched, so this is safe to
put in CI or a setup script.

Note on hashes: arXiv can re-render a PDF for the same version, so a sha256
mismatch on an `access: arxiv` entry is reported as a warning, not a failure.
For any other access class a mismatch is an error -- that is the signal that a
download went to the wrong document, which has already happened twice in this
corpus.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

PAPERS_DIR = os.path.join("raw", "papers")
MANIFEST = os.path.join(PAPERS_DIR, "manifest.jsonl")
UA = "Mozilla/5.0 (compatible; LLM-Evaluation-Wiki/1.0)"


def sha256(path: str, buf: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while chunk := fh.read(buf):
            h.update(chunk)
    return h.hexdigest()


def load_manifest() -> list[dict]:
    if not os.path.exists(MANIFEST):
        sys.exit(f"error: {MANIFEST} not found -- run from the repo root")
    with open(MANIFEST, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def download(url: str, dest: str, timeout: int = 60) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    tmp = dest + ".part"
    with urllib.request.urlopen(req, timeout=timeout) as resp, open(tmp, "wb") as out:
        head = resp.read(5)
        if not head.startswith(b"%PDF"):
            os.unlink(tmp)
            raise ValueError("response is not a PDF (paywall or interstitial?)")
        out.write(head)
        while chunk := resp.read(1 << 20):
            out.write(chunk)
    os.replace(tmp, dest)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true",
                    help="re-hash files that are already present")
    ap.add_argument("--stem", action="append", default=[],
                    help="only this stem (repeatable)")
    ap.add_argument("--sleep", type=float, default=1.0,
                    help="seconds between downloads (be polite to arxiv.org)")
    args = ap.parse_args()

    rows = load_manifest()
    if args.stem:
        want = set(args.stem)
        rows = [r for r in rows if r["stem"] in want]
        if not rows:
            sys.exit("error: no manifest entry matched --stem")

    os.makedirs(PAPERS_DIR, exist_ok=True)
    have = fetched = 0
    warnings: list[str] = []
    errors: list[str] = []
    unfetchable: list[str] = []

    for r in rows:
        stem, access, url = r["stem"], r.get("access"), r.get("url")
        dest = os.path.join(PAPERS_DIR, stem + ".pdf")

        if os.path.exists(dest):
            have += 1
            if args.verify and r.get("sha256"):
                got = sha256(dest)
                if got != r["sha256"]:
                    msg = f"{stem}: sha256 mismatch (manifest {r['sha256'][:12]}, disk {got[:12]})"
                    (warnings if access == "arxiv" else errors).append(msg)
            continue

        if not url:
            # No public URL: these are the ones that stay tracked in git-LFS.
            # If the file is missing here, the LFS object was not pulled.
            unfetchable.append(stem)
            continue

        try:
            download(url, dest)
        except (urllib.error.URLError, urllib.error.HTTPError, ValueError, OSError) as e:
            errors.append(f"{stem}: {type(e).__name__}: {e}")
            continue

        fetched += 1
        if r.get("sha256"):
            got = sha256(dest)
            if got != r["sha256"]:
                msg = f"{stem}: sha256 differs from manifest after fetch"
                (warnings if access == "arxiv" else errors).append(msg)
        print(f"  fetched {stem}")
        time.sleep(args.sleep)

    print(f"\npresent: {have}   fetched: {fetched}   "
          f"warnings: {len(warnings)}   errors: {len(errors)}")
    if unfetchable:
        print(f"\n{len(unfetchable)} entries have no public URL and are missing locally.")
        print("These live in git-LFS; run `git lfs pull` to get them:")
        for s in unfetchable[:20]:
            print(f"  {s}")
        if len(unfetchable) > 20:
            print(f"  ... and {len(unfetchable) - 20} more")
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

