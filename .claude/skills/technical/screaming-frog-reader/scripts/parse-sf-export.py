#!/usr/bin/env python3
"""parse-sf-export.py - Monarch Screaming Frog export reader helper.

Reads one or more Screaming Frog CSV exports from the same crawl (merged by
Address), runs the issue checks from the screaming-frog-reader skill, writes
every affected row to disk and prints a compact summary: issue counts by
severity, the top issues with sample URLs, and which checks could not run
because the export lacks the columns.

Usage:
    python3 -I parse-sf-export.py <export.csv> [more.csv ...] [--top N]
                                  [--sample N] [--thin-words N] [--out DIR]

Best input: Internal > All (HTML filter is fine). Tab exports such as Response
Codes, Page Titles, Meta Description, H1 and Images add to it.
Excel files: export as CSV first (File > Export, or Bulk Export as CSV).

Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import json
import os
import re
import sys
import urllib.parse
from collections import defaultdict

SCRIPT = "parse-sf-export"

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


SEVERITY_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3, "Review": 4}
FREE_LIMIT = 500


def read_csv(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8-sig", newline="") as fh:
        text = fh.read()
    lines = text.splitlines()
    # Older exports start with a one-cell title row such as "Internal - All"
    if lines and "," not in lines[0] and len(lines) > 1 and "Address" in lines[1]:
        text = "\n".join(lines[1:])
    delim = "\t" if text.split("\n", 1)[0].count("\t") > text.split("\n", 1)[0].count(",") else ","
    reader = csv.DictReader(text.splitlines(), delimiter=delim)
    # Rows with more cells than headers put the extras under a None key; drop them
    return [{k.strip(): (v or "").strip() for k, v in row.items() if isinstance(k, str) and isinstance(v, (str, type(None)))}
            for row in reader]


def num(v):
    if v is None or v == "":
        return None
    try:
        return float(str(v).replace(",", ""))
    except ValueError:
        return None


def col(row, *names):
    for n in names:
        if n in row and row[n] != "":
            return row[n]
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--top", type=int, default=25, help="issues to list in the summary")
    ap.add_argument("--sample", type=int, default=5, help="example rows per issue in the summary")
    ap.add_argument("--thin-words", type=int, default=200, help="word count below which a page is thin")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    pages: dict[str, dict] = {}
    image_rows: list[dict] = []
    columns: set[str] = set()
    files_read = []
    for f in args.files:
        if f.lower().endswith((".xlsx", ".xls")):
            fail(f"{os.path.basename(f)} is an Excel file. Export the tab as CSV in Screaming Frog and run again.")
        try:
            rows = read_csv(f)
        except Exception as exc:
            fail(f"Could not read {f}: {exc}")
        cols = set(rows[0].keys()) if rows else set()
        columns |= cols
        files_read.append({"file": os.path.abspath(f), "rows": len(rows), "columns": sorted(cols)})
        is_image_tab = ("Alt Text" in cols and ("Destination" in cols or "Source" in cols)) or (
            "Alt Text" in cols and "Title 1" not in cols and "Status Code" not in cols)
        if is_image_tab:
            image_rows.extend(rows)
            continue
        for r in rows:
            addr = r.get("Address")
            if not addr:
                continue
            pages.setdefault(addr, {}).update({k: v for k, v in r.items() if v != "" or k not in pages.get(addr, {})})

    if not pages and not image_rows:
        fail("No rows with an Address column were found. Is this a Screaming Frog export?")

    def is_html(r):
        ct = r.get("Content Type")
        return True if ct is None else ("html" in ct.lower())

    html_pages = {a: r for a, r in pages.items() if is_html(r)}

    def status(r):
        s = num(r.get("Status Code"))
        return int(s) if s is not None else None

    def indexable(r):
        ix = r.get("Indexability")
        if ix:
            return ix.strip().lower() == "indexable"
        robots = " ".join(filter(None, [r.get("Meta Robots 1"), r.get("X-Robots-Tag 1")])).lower()
        st = status(r)
        return (st in (None, 200)) and "noindex" not in robots

    issues: dict[str, dict] = {}
    skipped: list[str] = []

    def add(key, severity, label, why, row, **extra):
        it = issues.setdefault(key, {"issue": label, "severity": severity, "why": why, "rows": []})
        rec = {"url": row.get("Address") if isinstance(row, dict) else row}
        rec.update({k: v for k, v in extra.items() if v is not None})
        it["rows"].append(rec)

    have = lambda *c: all(x in columns for x in c)

    # ---- Status codes, redirects ------------------------------------------
    if have("Status Code"):
        for a, r in pages.items():
            st = status(r)
            if st is None:
                continue
            if 500 <= st < 600:
                add("5xx", "Critical", "5xx server errors", "Search engines cannot fetch these pages; repeated 5xx can drop them from the index.", r, status=st, inlinks=r.get("Inlinks"))
            elif 400 <= st < 500:
                add("4xx", "High", "4xx broken URLs (internal)", "Links to these URLs waste crawl and pass no value; fix the links or redirect.", r, status=st, inlinks=r.get("Inlinks"))
            elif st in (302, 303, 307):
                add("temp_redirect", "Medium", "Temporary redirects (302/303/307)", "Temporary redirects may not consolidate signals the way a 301 does when the move is permanent.", r, status=st, redirect_to=r.get("Redirect URL"))
    else:
        skipped.append("status codes (no Status Code column)")

    if have("Status Code", "Redirect URL"):
        redirect_to = {a: r.get("Redirect URL") for a, r in pages.items()
                       if (status(r) or 0) in range(300, 400) and r.get("Redirect URL")}
        for start in redirect_to:
            chain, seen, cur = [start], {start}, redirect_to[start]
            loop = False
            while cur:
                if cur in seen:
                    loop = True
                    break
                chain.append(cur)
                seen.add(cur)
                cur = redirect_to.get(cur)
            hops = len(chain) - 1
            if loop:
                add("redirect_loop", "Critical", "Redirect loops", "The URL never resolves; users and crawlers hit an error.", pages[start], chain=chain + [cur])
            elif hops >= 3:
                add("redirect_chain", "High", "Redirect chains (3+ hops)", "Each hop adds latency and risks losing signals; point links at the final URL.", pages[start], hops=hops, chain=chain)
    else:
        skipped.append("redirect chains and loops (needs Status Code and Redirect URL)")

    # ---- Indexability -------------------------------------------------------
    if have("Indexability") or have("Meta Robots 1") or have("X-Robots-Tag 1"):
        for a, r in html_pages.items():
            robots = " ".join(filter(None, [r.get("Meta Robots 1"), r.get("X-Robots-Tag 1")])).lower()
            if status(r) == 200 and ("noindex" in robots or (r.get("Indexability Status") or "").lower() == "noindex"):
                add("noindex", "Review", "noindex on 200 pages", "Confirm each should be excluded; noindex on a page that should rank is critical.", r, meta_robots=r.get("Meta Robots 1"), x_robots=r.get("X-Robots-Tag 1"))

    # ---- Canonicals ---------------------------------------------------------
    canon_col = "Canonical Link Element 1" if "Canonical Link Element 1" in columns else None
    if canon_col:
        for a, r in html_pages.items():
            c = r.get(canon_col)
            if not c or c == a:
                continue
            target = pages.get(c)
            if target is not None:
                ts = status(target)
                if ts is not None and ts != 200:
                    add("canonical_non200", "Critical", "Canonical points to a non-200 URL", "Search engines ignore a canonical that does not resolve to a 200 page.", r, canonical=c, canonical_status=ts)
                elif target.get(canon_col) and target.get(canon_col) != c:
                    add("canonical_conflict", "High", "Canonical chains or conflicts", "The canonical target canonicalizes elsewhere, so the signal is ambiguous.", r, canonical=c, target_canonical=target.get(canon_col))
    else:
        skipped.append("canonical checks (no Canonical Link Element 1 column)")

    # ---- Titles, descriptions, headings (indexable HTML only) --------------
    idx = {a: r for a, r in html_pages.items() if indexable(r)}
    if have("Title 1"):
        by_title = defaultdict(list)
        for a, r in idx.items():
            t = r.get("Title 1", "")
            if not t:
                add("title_missing", "High", "Missing title on indexable pages", "The title is the main on-page relevance signal and the SERP headline.", r)
                continue
            by_title[t].append(a)
            n = num(r.get("Title 1 Length"))
            n = int(n) if n is not None else len(t)
            if n > 60:
                add("title_long", "Medium", "Title over 60 characters", "Long titles are often truncated in results.", r, title=t, length=n, pixel_width=r.get("Title 1 Pixel Width"))
            elif n < 30:
                add("title_short", "Medium", "Title under 30 characters", "Short titles leave relevance and click appeal on the table.", r, title=t, length=n)
        for t, urls in by_title.items():
            if len(urls) > 1:
                for u in urls:
                    add("title_duplicate", "High", "Duplicate titles across indexable pages", "Duplicates blur which page should rank for the query.", idx[u], title=t, shared_with=len(urls) - 1)
    else:
        skipped.append("title checks (no Title 1 column)")

    if have("Meta Description 1"):
        by_desc = defaultdict(list)
        for a, r in idx.items():
            d = r.get("Meta Description 1", "")
            if not d:
                add("desc_missing", "High", "Missing meta description on indexable pages", "Google writes its own snippet, often a weaker one.", r)
                continue
            by_desc[d].append(a)
            n = num(r.get("Meta Description 1 Length"))
            n = int(n) if n is not None else len(d)
            if n > 160:
                add("desc_long", "Medium", "Meta description over 160 characters", "Likely truncated in results.", r, length=n)
            elif n < 70:
                add("desc_short", "Medium", "Meta description under 70 characters", "Too short to sell the click.", r, length=n)
        for d, urls in by_desc.items():
            if len(urls) > 1:
                for u in urls:
                    add("desc_duplicate", "High", "Duplicate meta descriptions across indexable pages", "Duplicate snippets make pages look interchangeable.", idx[u], description=d, shared_with=len(urls) - 1)
    else:
        skipped.append("meta description checks (no Meta Description 1 column)")

    if have("H1-1"):
        for a, r in idx.items():
            if not r.get("H1-1"):
                add("h1_missing", "High", "Missing H1 on indexable pages", "The H1 tells users and crawlers what the page is about.", r)
            elif r.get("H1-2"):
                add("h1_multiple", "High", "Multiple H1 tags", "Competing H1s dilute the page's main topic signal.", r, h1_1=r.get("H1-1"), h1_2=r.get("H1-2"))
    else:
        skipped.append("H1 checks (no H1-1 column)")

    # ---- Content, size, speed, orphans --------------------------------------
    if have("Word Count"):
        for a, r in idx.items():
            w = num(r.get("Word Count"))
            if w is not None and w < args.thin_words:
                add("thin", "Medium", f"Thin content (under {args.thin_words} words)", "Little unique text gives the page little to rank on; check templates first.", r, word_count=int(w))
    else:
        skipped.append("thin content (no Word Count column)")

    if have("Size (bytes)"):
        for a, r in html_pages.items():
            b = num(r.get("Size (bytes)"))
            if b is not None and b > 3 * 1024 * 1024:
                add("large", "Medium", "Page over 3 MB", "Heavy pages load slowly, especially on mobile.", r, size_bytes=int(b))
    if have("Response Time"):
        for a, r in html_pages.items():
            t = num(r.get("Response Time"))
            if t is not None and t > 1.0:
                add("slow", "Medium", "Response time over 1 second", "Slow server responses delay everything after them.", r, response_time_s=t)
    if have("Inlinks"):
        home = min(pages, key=len) if pages else None
        for a, r in idx.items():
            if num(r.get("Inlinks")) == 0 and a != home:
                add("orphan", "Medium", "No internal inlinks (orphan in this crawl)", "Pages without internal links get less crawl attention and link equity.", r)

    # ---- URL hygiene ---------------------------------------------------------
    hosts = set()
    for a in html_pages:
        p = urllib.parse.urlparse(a)
        hosts.add(p.netloc.lower())
        if re.search(r"[A-Z]", p.path):
            add("uppercase", "Low", "Uppercase characters in URL", "Mixed case can create duplicate URLs on case-sensitive servers.", a)
        if len(urllib.parse.parse_qsl(p.query)) > 3:
            add("params", "Low", "More than 3 URL parameters", "Parameter-heavy URLs often create crawl traps and duplicates.", a)
    bare = {h[4:] if h.startswith("www.") else h for h in hosts}
    for b in bare:
        if b in hosts and ("www." + b) in hosts:
            add("www_mixed", "Low", "Both www and non-www hosts crawled", "Pick one host and redirect the other.", f"{b} and www.{b}")

    # ---- Images --------------------------------------------------------------
    if image_rows:
        weak = re.compile(r"^(image|img|photo|picture|logo|banner|icon|graphic)?[\s_-]*\d*(\.(jpe?g|png|gif|webp|svg|avif))?$", re.I)
        for r in image_rows:
            alt = r.get("Alt Text", "")
            img = r.get("Destination") or r.get("Address")
            src = r.get("Source")
            if not alt:
                add("img_alt_missing", "High", "Images missing alt text", "Alt text is how search engines and screen readers understand images.", img, found_on=src)
            elif weak.match(alt.strip()) or re.search(r"\.(jpe?g|png|gif|webp)$", alt.strip(), re.I):
                add("img_alt_weak", "Low", "Non-descriptive alt text", "Alt text like a file name or 'image' adds nothing.", img, alt=alt, found_on=src)
    else:
        skipped.append("image alt text (no image export; add Images > All or All Image Inlinks)")
    skipped.append("mixed content (needs the Security > Mixed Content export)")

    # ---- Build output --------------------------------------------------------
    ordered = sorted(issues.items(), key=lambda kv: (SEVERITY_ORDER[kv[1]["severity"]], -len(kv[1]["rows"])))
    totals = defaultdict(lambda: {"issues": 0, "urls": set()})
    for key, it in ordered:
        totals[it["severity"]]["issues"] += 1
        for row in it["rows"]:
            totals[it["severity"]]["urls"].add(row["url"])
    severity_totals = {s: {"issue_types": totals[s]["issues"], "urls_affected": len(totals[s]["urls"])}
                       for s in SEVERITY_ORDER if s in totals}

    summary = {
        "urls_in_export": len(pages),
        "html_pages": len(html_pages),
        "indexable_html_pages": len(idx),
        "image_rows": len(image_rows),
        "files": [{"file": os.path.basename(f["file"]), "rows": f["rows"]} for f in files_read],
        "crawl_date": None,
        "crawl_date_note": "Screaming Frog CSVs carry no crawl date; ask the operator when the crawl ran.",
        "severity_totals": severity_totals,
        "issues": [{"key": k, "severity": it["severity"], "issue": it["issue"], "count": len(it["rows"]),
                    "why": it["why"], "examples": it["rows"][:args.sample]}
                   for k, it in ordered[:args.top]],
        "issue_types_total": len(ordered),
        "checks_not_run": skipped,
    }
    limits = []
    if len(pages) == FREE_LIMIT:
        limits.append(f"Export has exactly {FREE_LIMIT} URLs, the free Screaming Frog limit; the crawl was likely capped by license tier")
    if len(files_read) == 1 and not image_rows and not have("Title 1", "Meta Description 1", "H1-1"):
        limits.append("Single tab export; on-page checks are limited to the columns present")
    full = {"script": SCRIPT, "generated_at": _dt.datetime.now().astimezone().isoformat(),
            "files": files_read, "summary": summary,
            "issues": {k: it for k, it in ordered}}
    path = write_full(args.out or default_out_dir(), slug(os.path.splitext(os.path.basename(args.files[0]))[0]), full)
    emit({"summary": summary, "full_data_path": path,
          "row_count": sum(len(it["rows"]) for it in issues.values()),
          "source_limits": "; ".join(limits) or None})


if __name__ == "__main__":
    main()
