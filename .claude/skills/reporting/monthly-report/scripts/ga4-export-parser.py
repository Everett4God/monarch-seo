#!/usr/bin/env python3
"""ga4-export-parser.py - Monarch Google Analytics 4 export helper.

Reads a GA4 report CSV export (Share this report > Download File > CSV),
including the "#" comment header GA4 writes and multiple tables in one file.
Writes every row to disk and prints a compact summary per table: date range,
exact totals for additive metrics, top rows, and period-over-period changes
when the export holds a date comparison.

Usage:
    python3 -I ga4-export-parser.py <export.csv> [more.csv ...] [--top N] [--out DIR]

Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import io
import json
import os
import re
import sys

SCRIPT = "ga4-export-parser"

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


# Metrics that can be summed across rows. Users, rates, averages and per-user
# metrics are not additive across rows, so they are never summed.
ADDITIVE = re.compile(r"^(sessions|engaged sessions|views|event count|key events|conversions|"
                      r"total revenue|purchase revenue|revenue|transactions|ecommerce purchases|"
                      r"entrances|exits)$", re.I)
NOT_ADDITIVE_HINT = re.compile(r"user|rate|average|avg|per |duration|percentage|%", re.I)


def parse_number(v: str):
    v = (v or "").strip()
    if v in ("", "-", "(not set)"):
        return None
    pct = v.endswith("%")
    v = re.sub(r"[,$€£¥\s]", "", v.rstrip("%"))
    try:
        n = float(v)
    except ValueError:
        return None
    return round(n / 100.0, 10) if pct else n


def split_tables(text: str):
    """Return (meta, [table_rows, ...]) from a GA4 CSV with # comment blocks."""
    meta, tables, cur, pending_title = {}, [], [], None
    for line in text.splitlines():
        if line.startswith("#"):
            body = line.lstrip("#").strip()
            if cur:
                tables.append((pending_title, cur))
                cur = []
            m = re.match(r"(Start date|End date|Account|Property)\s*:\s*(.*)", body, re.I)
            if m:
                meta[m.group(1).lower().replace(" ", "_")] = m.group(2).strip()
            elif body and not set(body) <= set("-"):
                pending_title = body
            continue
        if not line.strip():
            if cur:
                tables.append((pending_title, cur))
                cur = []
            continue
        cur.append(line)
    if cur:
        tables.append((pending_title, cur))
    parsed = []
    for title, lines in tables:
        rows = list(csv.reader(io.StringIO("\n".join(lines))))
        if len(rows) >= 1:
            parsed.append((title, rows))
    return meta, parsed


def fmt_date(d):
    if d and re.fullmatch(r"\d{8}", d):
        return f"{d[:4]}-{d[4:6]}-{d[6:]}"
    return d


def summarize_table(title, rows, top):
    header, data = rows[0], rows[1:]
    numeric = []
    for i, h in enumerate(header):
        vals = [parse_number(r[i]) for r in data if i < len(r)]
        filled = [v for v in vals if v is not None]
        if data and len(filled) >= max(1, int(0.6 * len(data))):
            numeric.append(i)
    dims = [i for i in range(len(header)) if i not in numeric]
    range_col = next((i for i in dims if "date range" in header[i].lower()), None)
    dim_cols = [i for i in dims if i != range_col]
    metric_names = [header[i] for i in numeric]
    additive = [header[i] for i in numeric if ADDITIVE.match(header[i].strip())]
    not_summed = [m for m in metric_names if m not in additive]

    records = []
    for r in data:
        rec = {"_dim": " | ".join(r[i] for i in dim_cols if i < len(r)),
               "_range": r[range_col] if range_col is not None and range_col < len(r) else None}
        for i in numeric:
            rec[header[i]] = parse_number(r[i]) if i < len(r) else None
        records.append(rec)

    # GA4 can add a grand total row; never count it twice
    total_row = [r for r in records if r["_dim"].strip().lower() in ("grand total", "total", "totals")]
    records = [r for r in records if r not in total_row]

    ranges = []
    for r in records:
        if r["_range"] not in ranges:
            ranges.append(r["_range"])
    current = ranges[0]
    cur_rows = [r for r in records if r["_range"] == current]
    dim_name = " | ".join(header[i] for i in dim_cols) or "row"

    def totals(rs):
        return {m: sum(r.get(m) or 0 for r in rs) for m in additive}

    sort_metric = next((m for m in additive if m.lower() == "sessions"), additive[0] if additive else (metric_names[0] if metric_names else None))

    def slim(r):
        return {dim_name: r["_dim"], **{m: r.get(m) for m in metric_names}}

    s = {
        "title": title,
        "dimension": dim_name,
        "rows": len(cur_rows),
        "metrics": metric_names,
        "totals": totals(cur_rows),
        "not_summed": not_summed,
        "not_summed_note": "Users, rates and averages are not additive across rows; use GA4's own total for these.",
        "grand_total_row": slim(total_row[0]) if total_row else None,
        "sorted_by": sort_metric,
        "top_rows": [slim(r) for r in sorted(cur_rows, key=lambda r: -(r.get(sort_metric) or 0))[:top]] if sort_metric else [slim(r) for r in cur_rows[:top]],
        "has_other_row": any(r["_dim"].strip().lower() == "(other)" for r in records),
    }
    if len(ranges) > 1:
        prev = ranges[1]
        prev_rows = [r for r in records if r["_range"] == prev]
        tc, tp = totals(cur_rows), totals(prev_rows)
        s["comparison"] = {
            "current_range": current, "previous_range": prev,
            "totals_previous": tp,
            "change": {m: {"abs": tc[m] - tp[m], "pct": ((tc[m] - tp[m]) / tp[m] * 100) if tp[m] else None} for m in additive},
        }
        if sort_metric:
            pmap = {r["_dim"]: r for r in prev_rows}
            deltas = []
            for r in cur_rows:
                p = pmap.get(r["_dim"])
                if p is None:
                    continue
                a, b = r.get(sort_metric) or 0, p.get(sort_metric) or 0
                deltas.append({dim_name: r["_dim"], sort_metric: a, f"{sort_metric}_previous": b,
                               "delta": a - b, "pct": ((a - b) / b * 100) if b else None})
            s["comparison"]["top_gainers"] = sorted([d for d in deltas if d["delta"] > 0], key=lambda d: -d["delta"])[:top]
            s["comparison"]["top_losers"] = sorted([d for d in deltas if d["delta"] < 0], key=lambda d: d["delta"])[:top]
    return s, [{"date_range": r["_range"], **slim(r)} for r in records]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    out_tables, full, limits, metas = [], [], [], []
    for f in args.files:
        if f.lower().endswith((".xlsx", ".xls")):
            fail(f"{os.path.basename(f)} is an Excel file. Download the GA4 report as CSV and run again.")
        try:
            with open(f, encoding="utf-8-sig", errors="replace") as fh:
                meta, tables = split_tables(fh.read())
        except Exception as exc:
            fail(f"Could not read {f}: {exc}")
        meta = {k: (fmt_date(v) if "date" in k else v) for k, v in meta.items()}
        metas.append({"file": os.path.basename(f), **{k: meta[k] for k in ("start_date", "end_date") if k in meta}})
        for title, rows in tables:
            s, rows_out = summarize_table(title, rows, args.top)
            s["file"] = os.path.basename(f)
            s["date_range"] = {"start": meta.get("start_date"), "end": meta.get("end_date")}
            out_tables.append(s)
            full.append({"file": os.path.basename(f), "title": title, "rows": rows_out})
            if s["has_other_row"]:
                limits.append(f'{s["file"]} / {title or s["dimension"]}: "(other)" row present; GA4 grouped low-volume values because of cardinality limits')
    if not out_tables:
        fail("No tables found. Is this a GA4 CSV export?")
    limits.append("GA4 CSV exports do not say whether a report was sampled or thresholded; check the report's data quality icon in GA4")
    summary = {"files": metas, "tables": out_tables}
    path = write_full(args.out or default_out_dir(), slug(os.path.splitext(os.path.basename(args.files[0]))[0]),
                      {"script": SCRIPT, "generated_at": _dt.datetime.now().astimezone().isoformat(),
                       "summary": summary, "tables": full})
    emit({"summary": summary, "full_data_path": path,
          "row_count": sum(len(t["rows"]) for t in full), "source_limits": "; ".join(limits)})


if __name__ == "__main__":
    main()
