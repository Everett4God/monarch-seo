#!/usr/bin/env python3
"""wayback-fetch.py - Monarch Wayback Machine helper.

Lists the Wayback Machine's captures of one URL (CDX API), writes the full
capture list to disk and prints a compact summary: capture count, first and
latest capture with exact timestamps and archive links, status code mix, and
how many captures changed content.

Usage:
    python3 -I wayback-fetch.py <url> [--from YYYYMMDD] [--to YYYYMMDD]
                                      [--limit N] [--prefix] [--out DIR]

--prefix   include every URL under this path, not just the exact URL

No key needed. Archive.org rate-limits heavy use; keep calls modest.
Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

SCRIPT = "wayback-fetch"
CDX = "https://web.archive.org/cdx/search/cdx"

# --------------------------------------------------------------------------
# Output contract helpers (same shape in every Monarch helper script)
# --------------------------------------------------------------------------
def default_out_dir() -> str:
    """data/script-output inside a client folder, else ./script-output."""
    base = os.path.join(os.getcwd(), "data") if os.path.isdir("data") else os.getcwd()
    return os.path.join(base, "script-output")


def slug(text: str, limit: int = 60) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    return (s[:limit].rstrip("-")) or "output"


def write_full(out_dir: str, name: str, data) -> str:
    os.makedirs(out_dir, exist_ok=True)
    stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    path = os.path.abspath(os.path.join(out_dir, f"{SCRIPT}-{name}-{stamp}.json"))
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    return path


def emit(obj, code: int = 0) -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    print(json.dumps(obj, ensure_ascii=False, indent=2))
    sys.exit(code)


def fail(message: str, code: int = 1) -> None:
    emit({"summary": None, "error": message, "full_data_path": None,
          "row_count": 0, "source_limits": None}, code)



def ts_iso(ts: str) -> str:
    try:
        return _dt.datetime.strptime(ts[:14], "%Y%m%d%H%M%S").strftime("%Y-%m-%d %H:%M:%S UTC")
    except ValueError:
        return ts


def summarize(rows: list[dict], limit: int, sample: int = 10) -> dict:
    if not rows:
        return {"captures": 0}
    first, last = rows[0], rows[-1]
    digests = [r.get("digest") for r in rows]
    changes = sum(1 for a, b in zip(digests, digests[1:]) if a != b)
    def link(r):
        return f'https://web.archive.org/web/{r["timestamp"]}/{r["original"]}'
    years = Counter(r["timestamp"][:4] for r in rows)
    return {
        "captures": len(rows),
        "first_capture": {"timestamp": first["timestamp"], "utc": ts_iso(first["timestamp"]),
                          "status": first.get("statuscode"), "archive_url": link(first)},
        "latest_capture": {"timestamp": last["timestamp"], "utc": ts_iso(last["timestamp"]),
                           "status": last.get("statuscode"), "archive_url": link(last)},
        "status_codes": dict(Counter(r.get("statuscode") for r in rows)),
        "unique_content_versions": len(set(digests)),
        "content_changes_between_captures": changes,
        "captures_by_year": dict(sorted(years.items())),
        "latest_captures": [{"utc": ts_iso(r["timestamp"]), "status": r.get("statuscode"),
                             "archive_url": link(r)} for r in rows[-sample:][::-1]],
        "hit_limit": len(rows) >= limit,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("url")
    ap.add_argument("--from", dest="date_from", default=None)
    ap.add_argument("--to", dest="date_to", default=None)
    ap.add_argument("--limit", type=int, default=5000)
    ap.add_argument("--prefix", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--timeout", type=float, default=60.0)
    args = ap.parse_args()

    target = re.sub(r"^https?://", "", args.url.strip(), flags=re.I)
    params = [("url", target), ("output", "json"), ("limit", str(args.limit)),
              ("fl", "timestamp,original,statuscode,mimetype,digest,length")]
    if args.prefix:
        params.append(("matchType", "prefix"))
    if args.date_from:
        params.append(("from", args.date_from))
    if args.date_to:
        params.append(("to", args.date_to))
    req = urllib.request.Request(CDX + "?" + urllib.parse.urlencode(params),
                                 headers={"User-Agent": "MonarchSEO wayback-fetch"})
    try:
        with urllib.request.urlopen(req, timeout=args.timeout) as resp:
            text = resp.read().decode("utf-8", errors="replace").strip()
    except urllib.error.HTTPError as e:
        fail(f"Wayback CDX returned HTTP {e.code}" + (" (rate limited; wait a minute)" if e.code in (429, 503) else ""))
    except Exception as exc:
        fail(f"Could not reach the Wayback Machine: {type(exc).__name__}: {exc}")

    table = json.loads(text) if text else []
    rows = [dict(zip(table[0], r)) for r in table[1:]] if table else []
    rows.sort(key=lambda r: r["timestamp"])
    summary = {"url": args.url, "query": dict(params)} | summarize(rows, args.limit)

    limits = []
    if summary.get("hit_limit"):
        limits.append(f"Capture list stopped at --limit {args.limit}; older or newer captures may exist")
    if not rows:
        limits.append("No captures found; the Wayback Machine may not have archived this URL")
    path = write_full(args.out or default_out_dir(), slug(target),
                      {"script": SCRIPT, "fetched_at": _dt.datetime.now().astimezone().isoformat(),
                       "summary": summary, "captures": rows})
    emit({"summary": summary, "full_data_path": path, "row_count": len(rows),
          "source_limits": "; ".join(limits) or None})


if __name__ == "__main__":
    main()
