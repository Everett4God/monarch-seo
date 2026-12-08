#!/usr/bin/env python3
"""gsc-export-parser.py - Monarch Google Search Console export helper.

Reads a Search Console Performance export (the .zip from Export > Download CSV,
a folder of its CSVs, or individual CSV/TSV files such as Queries.csv and
Pages.csv), writes every row to disk as structured JSON and prints a compact
summary per table: exact totals, top rows, position buckets, CTR by position
band, striking-distance rows, period-over-period movers (for compare exports)
and the daily trend (Dates.csv).

Usage:
    python3 -I gsc-export-parser.py <export.zip | folder | file.csv ...> [--top N] [--out DIR]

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
import zipfile

SCRIPT = "gsc-export-parser"
UI_ROW_CAP = 1000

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


METRICS = ("clicks", "impressions", "ctr", "position")
BUCKETS = [("1-3", 0, 3.5), ("4-10", 3.5, 10.5), ("11-20", 10.5, 20.5),
           ("21-50", 20.5, 50.5), ("51+", 50.5, float("inf"))]


def parse_number(v: str):
    v = (v or "").strip()
    if v == "" or v == "-":
        return None
    pct = v.endswith("%")
    v = v.rstrip("%").replace(",", "")
    try:
        n = float(v)
    except ValueError:
        return None
    return round(n / 100.0, 10) if pct else n


def load_tables(inputs: list[str]) -> dict[str, list[list[str]]]:
    tables: dict[str, list[list[str]]] = {}

    def add(name: str, text: str):
        text = text.lstrip("﻿")
        first = text.split("\n", 1)[0]
        delim = "\t" if first.count("\t") > first.count(",") else ","
        rows = [r for r in csv.reader(io.StringIO(text), delimiter=delim) if any(c.strip() for c in r)]
        if rows:
            base = os.path.splitext(os.path.basename(name))[0]
            key, i = base, 2
            while key in tables:
                key, i = f"{base}-{i}", i + 1
            tables[key] = rows

    for item in inputs:
        if os.path.isdir(item):
            for fn in sorted(os.listdir(item)):
                if fn.lower().endswith((".csv", ".tsv")):
                    with open(os.path.join(item, fn), encoding="utf-8-sig", errors="replace") as fh:
                        add(fn, fh.read())
        elif item.lower().endswith(".zip"):
            with zipfile.ZipFile(item) as z:
                for fn in sorted(z.namelist()):
                    if fn.lower().endswith((".csv", ".tsv")) and not fn.startswith("__MACOSX"):
                        add(fn, z.read(fn).decode("utf-8-sig", errors="replace"))
        elif item.lower().endswith((".xlsx", ".xls")):
            fail(f"{os.path.basename(item)} is an Excel file. In Search Console choose Export > Download CSV and run again.")
        else:
            with open(item, encoding="utf-8-sig", errors="replace") as fh:
                add(item, fh.read())
    return tables


def classify(header: list[str]):
    """Map columns to (dimension, metric, period) where period is None or a label."""
    cols = []
    for h in header:
        hl = h.strip().lower()
        metric = next((m for m in METRICS if re.search(rf"\b{m}\b", hl)), None)
        if metric:
            period = re.sub(rf"\b{metric}\b", "", h, flags=re.I).strip(" :-") or None
            cols.append(("metric", metric, period, h))
        else:
            cols.append(("dimension", None, None, h))
    return cols


def bucket_of(pos):
    for name, lo, hi in BUCKETS:
        if lo <= pos < hi:
            return name
    return None


def table_summary(name: str, rows: list[list[str]], top: int):
    header, data = rows[0], rows[1:]
    cols = classify(header)
    dims = [c for c in cols if c[0] == "dimension"]
    metrics = [c for c in cols if c[0] == "metric"]
    if not metrics:  # Filters.csv and similar: keep verbatim
        return {"kind": "info", "rows": [dict(zip(header, r)) for r in data]}, [dict(zip(header, r)) for r in data]

    periods = []
    for c in metrics:
        if c[2] not in periods:
            periods.append(c[2])
    current = periods[0]
    previous = periods[1] if len(periods) > 1 else None

    records = []
    for r in data:
        rec = {"_dim": " | ".join(r[i] for i, c in enumerate(cols) if c[0] == "dimension" and i < len(r))}
        for i, c in enumerate(cols):
            if i >= len(r):
                continue
            if c[0] == "dimension":
                rec[c[3]] = r[i]
            else:
                key = c[1] if c[2] in (None, current) else f"{c[1]}_previous"
                rec[key] = parse_number(r[i])
        records.append(rec)

    dim_name = " | ".join(c[3] for c in dims) or "row"
    is_dates = dims and dims[0][3].strip().lower() == "date"
    clicks = sum(r.get("clicks") or 0 for r in records)
    impr = sum(r.get("impressions") or 0 for r in records)
    weighted_pos = None
    pos_rows = [r for r in records if r.get("position") is not None and r.get("impressions")]
    if pos_rows:
        weighted_pos = sum(r["position"] * r["impressions"] for r in pos_rows) / sum(r["impressions"] for r in pos_rows)

    def slim(r):
        out = {dim_name: r["_dim"]}
        for k in ("clicks", "impressions", "ctr", "position", "clicks_previous", "impressions_previous", "ctr_previous", "position_previous"):
            if r.get(k) is not None:
                out[k] = r[k]
        return out

    s = {
        "kind": "dates" if is_dates else "dimension",
        "dimension": dim_name,
        "rows": len(records),
        "period_current": current,
        "period_previous": previous,
        "totals": {"clicks": clicks, "impressions": impr,
                   "ctr_computed": (clicks / impr) if impr else None,
                   "position_impression_weighted": weighted_pos},
        "totals_note": ("Daily rows; these totals match the Performance chart." if is_dates else
                        "Sums of the rows in this table. Search Console leaves anonymized queries out of "
                        "query rows, so query totals run below the chart totals in Dates."
                        if "quer" in dim_name.lower() else "Sums of the rows in this table."),
    }
    if previous is not None:
        pc = sum(r.get("clicks_previous") or 0 for r in records)
        pi = sum(r.get("impressions_previous") or 0 for r in records)
        s["totals_previous"] = {"clicks": pc, "impressions": pi}
        s["change"] = {"clicks": clicks - pc, "clicks_pct": ((clicks - pc) / pc * 100) if pc else None,
                       "impressions": impr - pi, "impressions_pct": ((impr - pi) / pi * 100) if pi else None}

    if is_dates:
        series = sorted(records, key=lambda r: r["_dim"])
        withc = [r for r in series if r.get("clicks") is not None]
        s["first_date"] = series[0]["_dim"] if series else None
        s["last_date"] = series[-1]["_dim"] if series else None
        if withc:
            best = max(withc, key=lambda r: r["clicks"])
            worst = min(withc, key=lambda r: r["clicks"])
            s["best_day"] = slim(best)
            s["worst_day"] = slim(worst)
            s["daily_clicks_avg"] = clicks / len(withc)
        return s, [slim(r) for r in series]

    s["top_by_clicks"] = [slim(r) for r in sorted(records, key=lambda r: -(r.get("clicks") or 0))[:top]]
    if any(r.get("position") is not None for r in records):
        b = {name: {"rows": 0, "clicks": 0.0, "impressions": 0.0} for name, *_ in BUCKETS}
        for r in records:
            p = r.get("position")
            if p is None:
                continue
            k = bucket_of(p)
            b[k]["rows"] += 1
            b[k]["clicks"] += r.get("clicks") or 0
            b[k]["impressions"] += r.get("impressions") or 0
        for v in b.values():
            v["ctr"] = (v["clicks"] / v["impressions"]) if v["impressions"] else None
        s["position_buckets"] = b
        s["position_buckets_note"] = "Average position; 1-3 means under 3.5, 4-10 under 10.5, and so on."
        s["striking_distance"] = [slim(r) for r in sorted(
            (r for r in records if r.get("position") is not None and 4 <= r["position"] <= 20),
            key=lambda r: -(r.get("impressions") or 0))[:top]]
        s["striking_distance_total"] = sum(1 for r in records if r.get("position") is not None and 4 <= r["position"] <= 20)
    if previous is not None:
        movers = [r for r in records if r.get("clicks") is not None and r.get("clicks_previous") is not None]
        for r in movers:
            r["_delta"] = r["clicks"] - r["clicks_previous"]
        s["top_gainers"] = [slim(r) | {"clicks_delta": r["_delta"]} for r in sorted(movers, key=lambda r: -r["_delta"])[:top] if r["_delta"] > 0]
        s["top_losers"] = [slim(r) | {"clicks_delta": r["_delta"]} for r in sorted(movers, key=lambda r: r["_delta"])[:top] if r["_delta"] < 0]
    return s, [slim(r) for r in records]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    try:
        tables = load_tables(args.inputs)
    except Exception as exc:
        fail(f"Could not read the export: {type(exc).__name__}: {exc}")
    if not tables:
        fail("No CSV tables found in the input.")

    summaries, full_rows, limits = {}, {}, []
    for name, rows in tables.items():
        s, rows_out = table_summary(name, rows, args.top)
        summaries[name] = s
        full_rows[name] = rows_out
        if s.get("kind") == "dimension" and s["rows"] == UI_ROW_CAP:
            limits.append(f"{name}: exactly {UI_ROW_CAP} rows, the Search Console UI export cap; full data needs the API or Looker Studio")
    filters = next((v["rows"] for k, v in summaries.items() if v.get("kind") == "info" and k.lower().startswith("filter")), None)
    summary = {"tables": summaries, "filters": filters,
               "inputs": [os.path.basename(i) for i in args.inputs]}
    path = write_full(args.out or default_out_dir(), slug(os.path.splitext(os.path.basename(args.inputs[0].rstrip("/\\")))[0]),
                      {"script": SCRIPT, "generated_at": _dt.datetime.now().astimezone().isoformat(),
                       "summary": summary, "rows": full_rows})
    emit({"summary": summary, "full_data_path": path,
          "row_count": sum(len(v) for v in full_rows.values()),
          "source_limits": "; ".join(limits) or None})


if __name__ == "__main__":
    main()
