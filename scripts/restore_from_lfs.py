#!/usr/bin/env python3
"""Restore raw/papers PDFs from LFS objects still held in git history.

`fetch_papers.py` re-downloads papers from their arXiv/ACL URLs. This script is
the other recovery path: for papers that were once committed to this repo and
later untracked (see CLAUDE.md "论文 PDF 的分层管理"), the LFS objects are still
in git history and on the remote, so the bytes can be recovered exactly -- the
manifest `sha256` IS the LFS oid, so every restored file is verified byte-exact.

    python3 scripts/restore_from_lfs.py --list                 # what is missing
    python3 scripts/restore_from_lfs.py                         # restore all
    python3 scripts/restore_from_lfs.py --batch batch.tsv       # restore a subset

Idempotent: a file already on disk with the right sha256 is skipped, so an
interrupted run can simply be re-run.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys

PAPERS_DIR = os.path.join("raw", "papers")
MANIFEST = os.path.join(PAPERS_DIR, "manifest.jsonl")
# The commit whose tree still carries the LFS pointers for the untracked papers.
SOURCE_REF = "1904fce"
REMOTE = "github"
FETCH_CHUNK = 40


def sha256(path: str, buf: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while chunk := fh.read(buf):
            h.update(chunk)
    return h.hexdigest()


def object_path(oid: str) -> str:
    return os.path.join(".git", "lfs", "objects", oid[:2], oid[2:4], oid)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def load_manifest() -> dict[str, dict]:
    rows = {}
    with open(MANIFEST, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                row = json.loads(line)
                rows[row["stem"]] = row
    return rows


def tree_stems() -> set[str]:
    out = run(["git", "ls-tree", "-r", "--name-only", SOURCE_REF, "--", PAPERS_DIR])
    if out.returncode != 0:
        print(f"error: git ls-tree {SOURCE_REF} failed: {out.stderr}", file=sys.stderr)
        sys.exit(2)
    stems = set()
    for name in out.stdout.splitlines():
        if name.endswith(".pdf"):
            stems.add(os.path.basename(name)[:-4])
    return stems


def targets(man: dict[str, dict]) -> list[tuple[str, str, int]]:
    """Stems in the manifest whose PDF is absent on disk but present in SOURCE_REF."""
    on_disk = {f[:-4] for f in os.listdir(PAPERS_DIR)
               if f.endswith(".pdf") and not f.startswith("._")}
    in_tree = tree_stems()
    return [(s, man[s]["sha256"], man[s].get("bytes") or 0)
            for s in sorted(man)
            if s not in on_disk and s in in_tree and man[s].get("sha256")]


def fetch_objects(stems: list[str]) -> None:
    """Pull the LFS objects for these stems into .git/lfs/objects, in chunks."""
    for i in range(0, len(stems), FETCH_CHUNK):
        chunk = stems[i:i + FETCH_CHUNK]
        include = ",".join(f"{PAPERS_DIR}/{s}.pdf" for s in chunk)
        out = run(["git", "-c", "lfs.concurrenttransfers=8",
                   "lfs", "fetch", REMOTE, SOURCE_REF, "-I", include])
        if out.returncode != 0:
            print(f"  warn: lfs fetch chunk {i//FETCH_CHUNK} rc={out.returncode}: "
                  f"{out.stderr.strip()[:200]}", file=sys.stderr)


def materialise(stem: str, oid: str) -> tuple[bool, str]:
    """Write raw/papers/<stem>.pdf from the pointer in SOURCE_REF. Verifies sha256."""
    dest = os.path.join(PAPERS_DIR, stem + ".pdf")
    tmp = dest + ".restore-tmp"
    pointer = run(["git", "cat-file", "blob", f"{SOURCE_REF}:{PAPERS_DIR}/{stem}.pdf"])
    if pointer.returncode != 0:
        return False, "pointer blob missing"
    with open(tmp, "wb") as fh:
        smudge = subprocess.run(["git", "lfs", "smudge"],
                                input=pointer.stdout.encode(), stdout=fh,
                                stderr=subprocess.PIPE)
    if smudge.returncode != 0:
        os.path.exists(tmp) and os.remove(tmp)
        return False, f"smudge rc={smudge.returncode} {smudge.stderr.decode()[:120]}"
    got = sha256(tmp)
    if got != oid:
        os.remove(tmp)
        return False, f"sha256 mismatch (got {got[:12]}, want {oid[:12]})"
    os.replace(tmp, dest)
    return True, "ok"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true", help="only report what is missing")
    ap.add_argument("--batch", help="TSV of stem<TAB>sha256[<TAB>bytes] to restore")
    ap.add_argument("--no-fetch", action="store_true",
                    help="only use objects already in .git/lfs/objects")
    args = ap.parse_args()

    if not os.path.isdir(PAPERS_DIR):
        print("error: run from the repo root", file=sys.stderr)
        return 2
    man = load_manifest()

    if args.batch:
        todo = []
        with open(args.batch, encoding="utf-8") as fh:
            for line in fh:
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 2 and parts[0]:
                    todo.append((parts[0], parts[1], int(parts[2]) if len(parts) > 2 else 0))
    else:
        todo = targets(man)

    total_bytes = sum(b for _, _, b in todo)
    print(f"{len(todo)} papers to restore ({total_bytes/1e9:.2f} GB)")
    if args.list:
        for stem, oid, b in todo:
            cached = "cached" if os.path.exists(object_path(oid)) else "remote"
            print(f"  {cached:6s} {b:>9d}  {stem}")
        return 0
    if not todo:
        return 0

    # skip anything already correct on disk (makes re-runs cheap)
    pending = []
    for stem, oid, b in todo:
        dest = os.path.join(PAPERS_DIR, stem + ".pdf")
        if os.path.exists(dest) and sha256(dest) == oid:
            continue
        pending.append((stem, oid, b))
    print(f"  {len(todo) - len(pending)} already on disk and verified; {len(pending)} to go")

    if not args.no_fetch:
        need = [s for s, oid, _ in pending if not os.path.exists(object_path(oid))]
        print(f"  fetching {len(need)} objects from {REMOTE} {SOURCE_REF} ...", flush=True)
        if need:
            fetch_objects(need)

    ok, failed = 0, []
    for i, (stem, oid, _) in enumerate(pending, 1):
        good, why = materialise(stem, oid)
        if good:
            ok += 1
        else:
            failed.append((stem, why))
            print(f"  FAIL {stem}: {why}", flush=True)
        if i % 25 == 0:
            print(f"  ... {i}/{len(pending)} restored={ok} failed={len(failed)}", flush=True)

    print(f"restored {ok}/{len(pending)}; {len(failed)} failed")
    for stem, why in failed:
        print(f"  failed: {stem}  {why}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())



