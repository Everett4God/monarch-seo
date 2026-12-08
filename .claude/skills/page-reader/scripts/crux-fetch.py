#!/usr/bin/env python3
"""crux-fetch.py - Monarch Chrome UX Report (CrUX) helper.

Queries the CrUX API for a URL or an origin, writes the full response to disk
and prints a compact summary: exact p75 values and good / needs improvement /
poor shares for LCP, INP, CLS, FCP and TTFB, plus the collection period.

Usage:
    python3 -I crux-fetch.py <url-or-origin> [--origin] [--form-factor PHONE|DESKTOP|TABLET|ALL]
                                             [--no-fallback] [--out DIR]

--origin        query the whole origin instead of the exact URL
--no-fallback   when a URL has no data, do not retry at the origin level

API key (required): MONARCH_GOOGLE_KEY environment variable, a free
Google Cloud API key with the Chrome UX Report API enabled.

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

SCRIPT = "crux-fetch"
ENDPOINT = "https://chromeuxreport.googleapis.com/v1/records:queryRecord"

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


METRICS = {
    "largest_contentful_paint": "lcp_ms",
    "interaction_to_next_paint": "inp_ms",
    "cumulative_layout_shift": "cls",
    "first_contentful_paint": "fcp_ms",
    "experimental_time_to_first_byte": "ttfb_ms",
}


class NoData(Exception):
    pass


def query(body: dict, key: str, timeout: float) -> dict:
    req = urllib.request.Request(
        ENDPOINT + "?" + urllib.parse.urlencode({"key": key}),
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST")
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
        if e.code == 404:
            raise NoData(detail) from None
        raise RuntimeError(f"CrUX returned HTTP {e.code}: {str(detail).rstrip('.')}") from None


def summarize(data: dict) -> dict:
    rec = data.get("record") or {}
    key = rec.get("key") or {}
    period = rec.get("collectionPeriod") or {}

    def ymd(d):
        return f'{d["year"]:04d}-{d["month"]:02d}-{d["day"]:02d}' if d else None

    metrics = {}
    for api_name, short in METRICS.items():
        m = (rec.get("metrics") or {}).get(api_name)
        if not m:
            continue
        hist = m.get("histogram") or []
        dens = [h.get("density") for h in hist]
        p75 = (m.get("percentiles") or {}).get("p75")
        if isinstance(p75, str):  # CLS comes back as a string such as "0.05"
            try:
                p75 = float(p75)
            except ValueError:
                pass
        metrics[short] = {
            "p75": p75,
            "good_pct": round(dens[0] * 100, 4) if len(dens) > 0 and dens[0] is not None else None,
            "needs_improvement_pct": round(dens[1] * 100, 4) if len(dens) > 1 and dens[1] is not None else None,
            "poor_pct": round(dens[2] * 100, 4) if len(dens) > 2 and dens[2] is not None else None,
            "thresholds": [h.get("end") for h in hist[:2]],
        }
    return {
        "queried": key.get("url") or key.get("origin"),
        "level": "url" if key.get("url") else "origin",
        "form_factor": key.get("formFactor", "ALL"),
        "collection_period": {"first": ymd(period.get("firstDate")), "last": ymd(period.get("lastDate"))},
        "metrics": metrics,
        "url_normalized": (data.get("urlNormalizationDetails") or {}).get("normalizedUrl"),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("target")
    ap.add_argument("--origin", action="store_true")
    ap.add_argument("--form-factor", choices=["PHONE", "DESKTOP", "TABLET", "ALL"], default="ALL")
    ap.add_argument("--no-fallback", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--timeout", type=float, default=60.0)
    args = ap.parse_args()

    key = os.environ.get("MONARCH_GOOGLE_KEY")
    if not key:
        fail("No API key. Set MONARCH_GOOGLE_KEY to a free Google Cloud API key with the "
             "Chrome UX Report API enabled. PSI (psi-fetch.py) includes CrUX field data "
             "without a key, within its shared quota.")

    target = args.target.strip()
    if not re.match(r"^https?://", target, re.I):
        target = "https://" + target
    parsed = urllib.parse.urlparse(target)
    origin = f"{parsed.scheme}://{parsed.netloc}"
    use_origin = args.origin or (parsed.path == "" and not parsed.query)

    body = {"origin": origin} if use_origin else {"url": target}
    if args.form_factor != "ALL":
        body["formFactor"] = args.form_factor

    attempts = []
    data = None
    try:
        data = query(body, key, args.timeout)
        attempts.append({"query": body, "result": "data"})
    except NoData as nd:
        attempts.append({"query": body, "result": f"no data: {nd}"})
        if not use_origin and not args.no_fallback:
            body = {k: v for k, v in body.items() if k != "url"} | {"origin": origin}
            try:
                data = query(body, key, args.timeout)
                attempts.append({"query": body, "result": "data"})
            except NoData as nd2:
                attempts.append({"query": body, "result": f"no data: {nd2}"})
    except Exception as exc:
        fail(str(exc))

    limits = ["CrUX data is a 28-day rolling average of real Chrome users (p75)"]
    if data is None:
        summary = {"target": target, "available": False, "attempts": attempts}
        limits.append("No CrUX data: the URL and origin do not have enough Chrome traffic")
        path = write_full(args.out or default_out_dir(), slug(target),
                          {"script": SCRIPT, "summary": summary, "responses": None})
        emit({"summary": summary, "full_data_path": path, "row_count": 0,
              "source_limits": "; ".join(limits)})

    s = summarize(data)
    s.update({"target": target, "available": True, "attempts": attempts})
    if len(attempts) > 1:
        limits.append("No data for the exact URL; values are for the whole origin")
    if s["collection_period"]["first"]:
        limits[0] += f' (collection period {s["collection_period"]["first"]} to {s["collection_period"]["last"]})'
    path = write_full(args.out or default_out_dir(), slug(target),
                      {"script": SCRIPT, "fetched_at": _dt.datetime.now().astimezone().isoformat(),
                       "summary": s, "response": data})
    emit({"summary": s, "full_data_path": path, "row_count": len(s["metrics"]),
          "source_limits": "; ".join(limits)})


if __name__ == "__main__":
    main()
