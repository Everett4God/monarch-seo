#!/usr/bin/env python3
"""psi-fetch.py - Monarch PageSpeed Insights helper.

Calls the PageSpeed Insights API (v5) for one URL, writes the full Lighthouse
response to disk and prints a compact summary: performance score, lab metrics,
field (CrUX) metrics, and the top opportunities with their exact savings.

Usage:
    python3 -I psi-fetch.py <url> [--strategy mobile|desktop|both] [--out DIR]
                                  [--top N] [--timeout SECONDS]

API key: read from the MONARCH_GOOGLE_KEY environment variable.
PSI works without a key, but the shared keyless quota is often exhausted
(HTTP 429); a free Google Cloud API key avoids that.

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

SCRIPT = "psi-fetch"
ENDPOINT = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"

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


LAB_AUDITS = {
    "lcp_ms": "largest-contentful-paint",
    "fcp_ms": "first-contentful-paint",
    "tbt_ms": "total-blocking-time",
    "cls": "cumulative-layout-shift",
    "speed_index_ms": "speed-index",
    "ttfb_ms": "server-response-time",
}
FIELD_METRICS = {
    "LARGEST_CONTENTFUL_PAINT_MS": "lcp_ms",
    "INTERACTION_TO_NEXT_PAINT": "inp_ms",
    "CUMULATIVE_LAYOUT_SHIFT_SCORE": "cls",
    "FIRST_CONTENTFUL_PAINT_MS": "fcp_ms",
    "EXPERIMENTAL_TIME_TO_FIRST_BYTE": "ttfb_ms",
}


def google_key() -> str | None:
    return os.environ.get("MONARCH_GOOGLE_KEY")


def call_psi(url: str, strategy: str, timeout: float) -> dict:
    params = [("url", url), ("strategy", strategy), ("category", "performance")]
    key = google_key()
    if key:
        params.append(("key", key))
    req = urllib.request.Request(ENDPOINT + "?" + urllib.parse.urlencode(params),
                                 headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        try:
            detail = json.loads(detail)["error"]["message"]
        except Exception:  # Google sometimes answers with an HTML error page
            detail = re.sub(r"<[^>]+>", " ", detail)
            detail = re.sub(r"\s+", " ", detail).strip()[:200] or e.reason
        hint = ""
        if e.code == 429:
            hint = (" The keyless PSI quota is shared and often used up; set MONARCH_GOOGLE_KEY "
                    "to a free Google Cloud API key with the PageSpeed Insights API enabled."
                    if not key else " This key has hit its PSI quota; wait and retry.")
        raise RuntimeError(f"PSI returned HTTP {e.code}: {str(detail).rstrip('.')}.{hint}") from None


def field_block(exp: dict | None) -> dict | None:
    if not exp or not exp.get("metrics"):
        return None
    out = {"id": exp.get("id"), "overall_category": exp.get("overall_category")}
    for api_name, short in FIELD_METRICS.items():
        m = exp["metrics"].get(api_name)
        if not m:
            continue
        p75 = m.get("percentile")
        if short == "cls" and p75 is not None:
            p75 = p75 / 100.0  # PSI reports CLS p75 multiplied by 100
        dist = m.get("distributions") or []
        out[short] = {
            "p75": p75,
            "category": m.get("category"),
            "good_pct": round(dist[0]["proportion"] * 100, 4) if len(dist) > 0 else None,
            "needs_improvement_pct": round(dist[1]["proportion"] * 100, 4) if len(dist) > 1 else None,
            "poor_pct": round(dist[2]["proportion"] * 100, 4) if len(dist) > 2 else None,
        }
    return out


def opportunities(audits: dict, top: int) -> list[dict]:
    rows = []
    for aid, a in audits.items():
        details = a.get("details") or {}
        saving_ms = details.get("overallSavingsMs")
        metric_savings = a.get("metricSavings") or {}
        if saving_ms is None and metric_savings:
            saving_ms = max((v for v in metric_savings.values() if isinstance(v, (int, float))), default=None)
        if not saving_ms or (a.get("score") is not None and a.get("score") >= 0.9):
            continue
        rows.append({
            "id": aid,
            "title": a.get("title"),
            "savings_ms": saving_ms,
            "savings_bytes": details.get("overallSavingsBytes"),
            "metric_savings": metric_savings or None,
            "display_value": a.get("displayValue"),
        })
    rows.sort(key=lambda r: r["savings_ms"], reverse=True)
    return rows[:top]


def summarize(data: dict, strategy: str, top: int) -> dict:
    lh = data.get("lighthouseResult") or {}
    audits = lh.get("audits") or {}
    perf = (lh.get("categories") or {}).get("performance") or {}
    score = perf.get("score")
    lab = {}
    for short, aid in LAB_AUDITS.items():
        a = audits.get(aid) or {}
        lab[short] = a.get("numericValue")
    url_field = field_block(data.get("loadingExperience"))
    origin_field = field_block(data.get("originLoadingExperience"))
    origin_fallback = bool((data.get("loadingExperience") or {}).get("origin_fallback"))
    if origin_fallback and not origin_field:
        origin_field = url_field
    return {
        "strategy": strategy,
        "final_url": lh.get("finalDisplayedUrl") or lh.get("finalUrl") or data.get("id"),
        "lighthouse_version": lh.get("lighthouseVersion"),
        "fetch_time": lh.get("fetchTime"),
        "performance_score": round(score * 100) if score is not None else None,
        "performance_score_raw": score,
        "lab": lab,
        "lab_note": "INP has no lab value; TBT is the lab proxy for interactivity.",
        "field_url": None if origin_fallback else url_field,
        "field_origin": origin_field,
        "field_is_origin_fallback": origin_fallback,
        "top_opportunities": opportunities(audits, top),
        "runtime_error": (lh.get("runtimeError") or {}).get("message"),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("url")
    ap.add_argument("--strategy", choices=["mobile", "desktop", "both"], default="mobile")
    ap.add_argument("--out", default=None)
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--timeout", type=float, default=120.0)
    args = ap.parse_args()

    url = args.url.strip()
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    strategies = ["mobile", "desktop"] if args.strategy == "both" else [args.strategy]

    results, raw, errors = {}, {}, {}
    for st in strategies:
        try:
            data = call_psi(url, st, args.timeout)
            raw[st] = data
            results[st] = summarize(data, st, args.top)
        except Exception as exc:
            errors[st] = str(exc)
    if not results:
        fail("; ".join(f"{k}: {v}" for k, v in errors.items()))

    limits = ["Lab data from a single Lighthouse run; field data from CrUX (28-day p75)"]
    for st, r in results.items():
        if r["field_is_origin_fallback"]:
            limits.append(f"{st}: no field data for this URL, field values are for the whole origin")
        elif not r["field_url"] and not r["field_origin"]:
            limits.append(f"{st}: no CrUX field data (low-traffic URL and origin); lab data only")
    summary = {"url": url, "results": results, "errors": errors or None,
               "key_used": bool(google_key())}
    path = write_full(args.out or default_out_dir(), slug(url),
                      {"script": SCRIPT, "url": url, "fetched_at": _dt.datetime.now().astimezone().isoformat(),
                       "summary": summary, "responses": raw})
    emit({"summary": summary, "full_data_path": path, "row_count": len(results),
          "source_limits": "; ".join(limits)})


if __name__ == "__main__":
    main()
