#!/usr/bin/env python3
"""Fill in authoritative titles for arXiv entries and flag mislabeled files.

Queries the arXiv API for every `access: arxiv` entry in the manifest, writes
the real title into the manifest with `title_source: arxiv`, and reports entries
whose filename slug does not plausibly describe that title. That is the check
that catches a download having landed on the wrong paper -- which has happened
five times in this corpus (see CLAUDE.md "已知的文件名错配问题").

    python3 scripts/enrich_arxiv_titles.py            # update manifest + report
    python3 scripts/enrich_arxiv_titles.py --dry-run   # report only

Titles already fetched are cached in .cache/arxiv_titles.json, so an
interrupted run resumes instead of re-querying. The arXiv API returns HTTP 429
under load and can also stall a connection open; both are handled by backoff
plus a short timeout, and whatever is already cached is kept.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

MANIFEST = os.path.join("raw", "papers", "manifest.jsonl")
CACHE = os.path.join(".cache", "arxiv_titles.json")
# https, not http: the http endpoint 301-redirects and that round trip costs a
# full request. Latency here is ~20 s regardless of how many ids are in the
# batch, so batch size should be large and the timeout generous.
API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"
STOP = {"the", "of", "and", "for", "with", "from", "using", "via", "under", "into",
        "that", "are", "not", "how", "why", "what", "can", "does", "you", "your",
        "when", "they", "their", "been", "more", "than", "its"}


def toks(s: str) -> set[str]:
    return {t for t in re.split(r"[^a-z0-9]+", s.lower())
            if len(t) > 3 and t not in STOP and not t.isdigit()}


def fetch_titles(ids: list[str], timeout: int) -> dict[str, str]:
    q = urllib.parse.urlencode({"id_list": ",".join(ids), "max_results": len(ids)})
    req = urllib.request.Request(f"{API}?{q}",
                                 headers={"User-Agent": "LLM-Eval-Wiki/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        root = ET.fromstring(resp.read())
    out = {}
    for entry in root.findall(f"{ATOM}entry"):
        raw_id = (entry.findtext(f"{ATOM}id") or "").rsplit("/", 1)[-1]
        base = re.sub(r"v\d+$", "", raw_id)
        title = " ".join((entry.findtext(f"{ATOM}title") or "").split())
        if base and title:
            out[base] = title
    return out


def load_cache() -> dict[str, str]:
    if os.path.exists(CACHE):
        with open(CACHE, encoding="utf-8") as fh:
            return json.load(fh)
    return {}


def save_cache(cache: dict[str, str]) -> None:
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    tmp = CACHE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(cache, fh, ensure_ascii=False, indent=0, sort_keys=True)
    os.replace(tmp, CACHE)


def harvest(ids: list[str], cache: dict[str, str], batch: int,
            sleep: float, timeout: int, retries: int) -> None:
    """Fill `cache` in place, saving after every batch so a kill is survivable."""
    todo = [i for i in ids if i not in cache]
    print(f"{len(ids)} arXiv ids, {len(ids) - len(todo)} already cached, "
          f"{len(todo)} to fetch in batches of {batch}", file=sys.stderr)
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        wait = sleep
        for attempt in range(1, retries + 1):
            try:
                got = fetch_titles(chunk, timeout)
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == retries:
                    print(f"  {chunk[0]}..: HTTP {e.code}, giving up on batch",
                          file=sys.stderr)
                    break
                wait = min(wait * 3, 120)
                print(f"  429, backing off {wait:.0f}s "
                      f"(attempt {attempt}/{retries})", file=sys.stderr)
                time.sleep(wait)
                continue
            except Exception as e:                 # noqa: BLE001 - report, move on
                print(f"  {chunk[0]}..: {type(e).__name__}: {e}", file=sys.stderr)
                if attempt == retries:
                    break
                time.sleep(wait)
                continue
            # a queried id that came back with nothing is recorded as "" so the
            # next run does not re-query it forever
            for cid in chunk:
                cache[cid] = got.get(cid, "")
            save_cache(cache)
            print(f"  cached {len(cache)}/{len(ids)}", file=sys.stderr)
            break
        time.sleep(sleep)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--batch", type=int, default=100)
    ap.add_argument("--sleep", type=float, default=4.0)
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--retries", type=int, default=4)
    ap.add_argument("--offline", action="store_true",
                    help="apply the existing cache without touching the network")
    args = ap.parse_args()

    if not os.path.exists(MANIFEST):
        sys.exit(f"error: {MANIFEST} not found -- run from the repo root")
    with open(MANIFEST, encoding="utf-8") as fh:
        rows = [json.loads(l) for l in fh if l.strip()]

    targets = [r for r in rows if r.get("arxiv")]
    ids = sorted({r["arxiv"] for r in targets})
    cache = load_cache()
    if not args.offline:
        harvest(ids, cache, args.batch, args.sleep, args.timeout, args.retries)

    mismatch, unresolved, filled = [], [], 0
    for r in targets:
        t = cache.get(r["arxiv"])
        if not t:
            unresolved.append(r["stem"])
            continue
        r["title"] = t
        r["title_source"] = "arxiv"
        filled += 1
        slug = r["stem"].split("-", 1)[1] if "-" in r["stem"] else ""
        a, b = toks(slug), toks(t)
        if a and b:
            ov = len(a & b) / min(len(a), len(b))
            if ov < 0.2:
                mismatch.append((ov, r["stem"], t))

    if not args.dry_run:
        with open(MANIFEST, "w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
        print(f"\nmanifest updated: {filled} authoritative titles from arXiv")
    else:
        print(f"\ndry run: {filled} titles would be filled")

    if unresolved:
        print(f"\n{len(unresolved)} arXiv ids have no title yet (not fetched, "
              f"withdrawn, or a typo in the filename):")
        for s in unresolved[:40]:
            print(f"  {s}")
        if len(unresolved) > 40:
            print(f"  ... and {len(unresolved) - 40} more")

    if mismatch:
        print(f"\n{len(mismatch)} filenames do NOT describe the arXiv paper they "
              f"claim. Each is either a bad slug or the wrong PDF entirely:")
        for ov, stem, t in sorted(mismatch):
            print(f"  [{ov:.2f}] {stem}\n         arXiv says: {t[:110]}")
    else:
        print("\nno filename/title mismatches found")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
