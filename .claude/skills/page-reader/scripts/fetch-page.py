#!/usr/bin/env python3
"""fetch-page.py - Monarch page-reader helper.

Fetches one URL twice: the raw source HTML (plain HTTP) and the rendered DOM
(headless Chromium through Playwright, when installed). Writes the complete
extraction to disk and prints a compact JSON summary to stdout.

Usage:
    python3 -I fetch-page.py <url> [--out DIR] [--no-render] [--mobile]
                                   [--timeout SECONDS] [--sample N]

Output contract (stdout):
    {"summary": {...}, "full_data_path": "...", "row_count": N,
     "source_limits": "..." or null}

Only the standard library is required. Rendering needs `pip install playwright`
and `python3 -m playwright install chromium`; without it the script falls back
to source HTML only and says so in `method` and `source_limits`.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import gzip
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from html.parser import HTMLParser

SCRIPT = "fetch-page"
USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/131.0 Safari/537.36 MonarchSEO")
MOBILE_UA = ("Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 "
             "(KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36 MonarchSEO")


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


# --------------------------------------------------------------------------
# HTML extraction (standard library parser)
# --------------------------------------------------------------------------
SKIP_TEXT = {"script", "style", "noscript", "template", "svg", "head", "title"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


class Extractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = None
        self._in_title = False
        self.metas: list[dict] = []
        self.links_rel: list[dict] = []
        self.headings: list[dict] = []
        self._heading = None
        self.images: list[dict] = []
        self.anchors: list[dict] = []
        self._anchor = None
        self.jsonld_raw: list[str] = []
        self._in_jsonld = False
        self._jsonld_buf: list[str] = []
        self.microdata_types: list[str] = []
        self.text_parts: list[str] = []
        self._skip_depth = 0
        self.html_lang = None

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag == "html" and a.get("lang"):
            self.html_lang = a["lang"]
        if tag == "title" and self.title is None:
            self._in_title = True
            self.title = ""
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links_rel.append(a)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._heading = {"level": int(tag[1]), "text": ""}
        elif tag == "img":
            self.images.append({
                "src": a.get("src") or a.get("data-src") or "",
                "alt": a.get("alt") if "alt" in a else None,
                "loading": a.get("loading", ""),
                "lazy_attr": bool(a.get("data-src") or a.get("data-lazy-src")),
            })
        elif tag == "a":
            self._anchor = {"href": a.get("href", ""), "rel": a.get("rel", ""), "text": ""}
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._in_jsonld = True
            self._jsonld_buf = []
        if "itemtype" in a:
            self.microdata_types.append(a["itemtype"])
        if tag in SKIP_TEXT and tag not in VOID:
            self._skip_depth += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self._heading:
            self._heading["text"] = re.sub(r"\s+", " ", self._heading["text"]).strip()
            self.headings.append(self._heading)
            self._heading = None
        elif tag == "a" and self._anchor is not None:
            self._anchor["text"] = re.sub(r"\s+", " ", self._anchor["text"]).strip()
            self.anchors.append(self._anchor)
            self._anchor = None
        elif tag == "script" and self._in_jsonld:
            self.jsonld_raw.append("".join(self._jsonld_buf).strip())
            self._in_jsonld = False
        if tag in SKIP_TEXT and tag not in VOID and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_jsonld:
            self._jsonld_buf.append(data)
            return
        if self._heading is not None:
            self._heading["text"] += data
        if self._anchor is not None:
            self._anchor["text"] += data
        if self._skip_depth == 0:
            self.text_parts.append(data)


def _meta(metas, key, value):
    for m in metas:
        if m.get(key, "").lower() == value:
            return m.get("content", "")
    return None


def _schema_types(node, out):
    if isinstance(node, dict):
        t = node.get("@type")
        if isinstance(t, list):
            out.extend(str(x) for x in t)
        elif t:
            out.append(str(t))
        for v in node.values():
            _schema_types(v, out)
    elif isinstance(node, list):
        for v in node:
            _schema_types(v, out)


def extract(html: str, base_url: str) -> dict:
    p = Extractor()
    try:
        p.feed(html)
        p.close()
    except Exception:  # malformed HTML: keep what was parsed
        pass
    host = urllib.parse.urlparse(base_url).hostname or ""
    host_root = host[4:] if host.startswith("www.") else host

    canonical = None
    hreflang = []
    for l in p.links_rel:
        rels = l.get("rel", "").lower().split()
        if "canonical" in rels and canonical is None:
            canonical = l.get("href", "")
        if "alternate" in rels and l.get("hreflang"):
            hreflang.append({"hreflang": l["hreflang"], "href": l.get("href", "")})

    internal, external, nofollow = [], [], 0
    for a in p.anchors:
        href = a["href"].strip()
        if not href or href.startswith(("#", "javascript:", "mailto:", "tel:")):
            continue
        absu = urllib.parse.urljoin(base_url, href)
        h = urllib.parse.urlparse(absu).hostname or ""
        h_root = h[4:] if h.startswith("www.") else h
        rec = {"href": absu, "text": a["text"], "rel": a["rel"]}
        if "nofollow" in a["rel"].lower():
            nofollow += 1
        (internal if h_root == host_root else external).append(rec)

    schema_blocks, schema_types, schema_errors = [], [], []
    for raw in p.jsonld_raw:
        try:
            parsed = json.loads(raw)
            schema_blocks.append(parsed)
            _schema_types(parsed, schema_types)
        except Exception as exc:
            schema_errors.append({"error": str(exc), "raw": raw[:2000]})

    text = re.sub(r"\s+", " ", " ".join(p.text_parts)).strip()
    words = re.findall(r"\w+", text)
    images = p.images
    for img in images:
        img["src"] = urllib.parse.urljoin(base_url, img["src"]) if img["src"] else ""

    return {
        "title": p.title.strip() if p.title is not None else None,
        "meta_description": _meta(p.metas, "name", "description"),
        "meta_robots": _meta(p.metas, "name", "robots"),
        "googlebot": _meta(p.metas, "name", "googlebot"),
        "viewport": _meta(p.metas, "name", "viewport"),
        "og_title": _meta(p.metas, "property", "og:title"),
        "og_description": _meta(p.metas, "property", "og:description"),
        "html_lang": p.html_lang,
        "canonical": canonical,
        "hreflang": hreflang,
        "headings": p.headings,
        "h1": [h["text"] for h in p.headings if h["level"] == 1],
        "h2": [h["text"] for h in p.headings if h["level"] == 2],
        "word_count": len(words),
        "text": text,
        "images": images,
        "image_count": len(images),
        "images_with_alt": sum(1 for i in images if i["alt"]),
        "images_missing_alt_attr": sum(1 for i in images if i["alt"] is None),
        "images_lazy": sum(1 for i in images if i["loading"].lower() == "lazy" or i["lazy_attr"]),
        "internal_links": internal,
        "external_links": external,
        "nofollow_links": nofollow,
        "schema_blocks": schema_blocks,
        "schema_types": sorted(set(schema_types)),
        "schema_parse_errors": schema_errors,
        "microdata_types": sorted(set(p.microdata_types)),
    }


FRAMEWORK_MARKERS = {
    "Next.js": "__NEXT_DATA__",
    "Nuxt": "__NUXT__",
    "Gatsby": "___gatsby",
    "Angular": "ng-version",
    "React (root marker)": "data-reactroot",
    "Initial state blob": "__INITIAL_STATE__",
    "Dynamic rendering hint": 'name="fragment"',
}


# --------------------------------------------------------------------------
# Fetching
# --------------------------------------------------------------------------
class _Redirects(urllib.request.HTTPRedirectHandler):
    def __init__(self):
        self.chain: list[dict] = []

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.chain.append({"url": req.full_url, "status": code, "location": newurl})
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch_source(url: str, timeout: float, ua: str) -> dict:
    handler = _Redirects()
    opener = urllib.request.build_opener(handler)
    req = urllib.request.Request(url, headers={
        "User-Agent": ua, "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
        "Accept-Encoding": "gzip, deflate", "Accept-Language": "en-US,en;q=0.9"})
    t0 = time.monotonic()
    try:
        resp = opener.open(req, timeout=timeout)
        status = resp.status
    except urllib.error.HTTPError as e:  # 4xx/5xx still carry a body
        resp, status = e, e.code
    body = resp.read()
    enc = (resp.headers.get("Content-Encoding") or "").lower()
    if enc == "gzip":
        body = gzip.decompress(body)
    elif enc == "deflate":
        body = zlib.decompress(body)
    charset = resp.headers.get_content_charset() or "utf-8"
    html = body.decode(charset, errors="replace")
    return {
        "final_url": resp.geturl() if hasattr(resp, "geturl") else url,
        "status": status,
        "redirects": handler.chain,
        "x_robots_tag": resp.headers.get("X-Robots-Tag"),
        "content_type": resp.headers.get("Content-Type"),
        "bytes": len(body),
        "fetch_ms": round((time.monotonic() - t0) * 1000),
        "html": html,
    }


def fetch_rendered(url: str, timeout: float, mobile: bool) -> dict:
    from playwright.sync_api import sync_playwright  # optional dependency

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        ctx_args = {"user_agent": MOBILE_UA if mobile else USER_AGENT}
        if mobile:
            ctx_args.update({"viewport": {"width": 412, "height": 915},
                             "is_mobile": True, "has_touch": True,
                             "device_scale_factor": 2.625})
        ctx = browser.new_context(**ctx_args)
        page = ctx.new_page()
        t0 = time.monotonic()
        wait = "networkidle"
        try:
            resp = page.goto(url, wait_until="networkidle", timeout=timeout * 1000)
        except Exception:
            wait = "load (network never went idle)"
            resp = page.goto(url, wait_until="load", timeout=timeout * 1000)
        render_ms = round((time.monotonic() - t0) * 1000)
        chain = []
        req = resp.request if resp else None
        while req is not None and req.redirected_from is not None:
            prev = req.redirected_from
            r = prev.response()
            chain.insert(0, {"url": prev.url, "status": r.status if r else None,
                             "location": req.url})
            req = prev
        html = page.content()
        final_url = page.url
        status = resp.status if resp else None
        browser.close()
    return {"final_url": final_url, "status": status, "redirects": chain,
            "render_ms": render_ms, "wait": wait, "html": html}


# --------------------------------------------------------------------------
def compare(rendered, source, key):
    r = rendered.get(key) if rendered else None
    s = source.get(key) if source else None
    if isinstance(r, list) or isinstance(s, list):
        r_v, s_v = r or [], s or []
        return {"rendered": r_v, "source": s_v, "in_source": bool(s_v),
                "match": r_v == s_v}
    return {"rendered": r, "source": s, "in_source": s is not None, "match": r == s}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("url")
    ap.add_argument("--out", default=None, help="output folder (default: data/script-output or ./script-output)")
    ap.add_argument("--no-render", action="store_true", help="skip the Playwright render")
    ap.add_argument("--mobile", action="store_true", help="mobile user agent and viewport")
    ap.add_argument("--timeout", type=float, default=45.0)
    ap.add_argument("--sample", type=int, default=25, help="links/images to show in the summary")
    args = ap.parse_args()

    url = args.url.strip()
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    ua = MOBILE_UA if args.mobile else USER_AGENT
    out_dir = args.out or default_out_dir()

    source = None
    source_err = None
    try:
        source = fetch_source(url, args.timeout, ua)
    except Exception as exc:
        source_err = f"{type(exc).__name__}: {exc}"

    rendered = None
    render_err = None
    if args.no_render:
        render_err = "skipped (--no-render)"
    else:
        try:
            rendered = fetch_rendered(url, args.timeout, args.mobile)
        except ImportError:
            render_err = ("Playwright is not installed; run pip install playwright, "
                          "then python3 -m playwright install chromium")
        except Exception as exc:
            render_err = f"{type(exc).__name__}: {str(exc).splitlines()[0]}"

    if source is None and rendered is None:
        fail(f"Could not fetch {url}. Source: {source_err}. Render: {render_err}")

    base = (rendered or source)["final_url"]
    src_x = extract(source["html"], source["final_url"]) if source else None
    ren_x = extract(rendered["html"], rendered["final_url"]) if rendered else None
    primary = ren_x or src_x

    if rendered and source:
        method = "Playwright (headless Chromium) render + source HTML"
    elif rendered:
        method = "Playwright render only (source fetch failed)"
    else:
        method = "Source HTML only - rendering not verified"

    raw_html = (source or rendered)["html"]
    markers = [name for name, needle in FRAMEWORK_MARKERS.items() if needle in raw_html]

    elements = {}
    for key in ("title", "meta_description", "canonical", "meta_robots", "h1", "h2", "hreflang"):
        elements[key] = compare(ren_x, src_x, key) if (ren_x and src_x) else {
            "rendered" if ren_x else "source": primary.get(key)}
    if "h2" in elements and "rendered" in elements["h2"]:
        elements["h2"] = {**elements["h2"], "count_rendered": len(ren_x["h2"]) if ren_x else None,
                          "count_source": len(src_x["h2"]) if src_x else None}

    def counts(x):
        if not x:
            return None
        return {"word_count": x["word_count"], "images": x["image_count"],
                "images_with_alt": x["images_with_alt"],
                "images_missing_alt_attr": x["images_missing_alt_attr"],
                "images_lazy": x["images_lazy"], "internal_links": len(x["internal_links"]),
                "external_links": len(x["external_links"]), "nofollow_links": x["nofollow_links"]}

    rc, sc = counts(ren_x), counts(src_x)
    word_delta = word_delta_pct = None
    if rc and sc:
        word_delta = rc["word_count"] - sc["word_count"]
        word_delta_pct = round(100.0 * word_delta / rc["word_count"], 1) if rc["word_count"] else None

    schema = []
    for t in primary["schema_types"]:
        schema.append({"type": t, "method": "JSON-LD",
                       "in_source": (t in src_x["schema_types"]) if (src_x and ren_x) else None})
    for t in primary["microdata_types"]:
        schema.append({"type": t, "method": "Microdata",
                       "in_source": (t in src_x["microdata_types"]) if (src_x and ren_x) else None})

    differs = [k for k, v in elements.items() if v.get("match") is False]
    for v in elements.values():  # keep long lists short in the summary
        for side in ("rendered", "source"):
            if isinstance(v.get(side), list) and len(v[side]) > 10:
                v[f"{side}_total"] = len(v[side])
                v[side] = v[side][:10]
    js_dependent = None
    bot_risk = None
    if rc and sc:
        js_schema = any(s["in_source"] is False for s in schema)
        js_dependent = bool(differs) or (word_delta_pct is not None and abs(word_delta_pct) > 20) or js_schema
        crit = any(k in differs for k in ("title", "h1", "canonical"))
        pct = abs(word_delta_pct or 0)
        if pct > 20 or crit or js_schema:
            bot_risk = "High"
        elif pct >= 5 or differs:
            bot_risk = "Medium"
        else:
            bot_risk = "Low"

    n = args.sample
    summary = {
        "url": url,
        "final_url": base,
        "method": method,
        "status": (rendered or source)["status"],
        "redirects": (rendered or source)["redirects"],
        "x_robots_tag": source["x_robots_tag"] if source else None,
        "render_ms": rendered["render_ms"] if rendered else None,
        "render_wait": rendered["wait"] if rendered else None,
        "source_fetch_ms": source["fetch_ms"] if source else None,
        "html_bytes": source["bytes"] if source else None,
        "mobile": args.mobile,
        "seo_elements": elements,
        "content_counts": {"rendered": rc, "source": sc,
                           "word_delta": word_delta, "word_delta_pct": word_delta_pct},
        "schema": schema,
        "schema_parse_errors": len(primary["schema_parse_errors"]),
        "elements_that_differ": differs,
        "js_dependent_content": js_dependent,
        "bot_risk": bot_risk,
        "framework_markers": markers,
        "html_lang": primary["html_lang"],
        "viewport": primary["viewport"],
        "headings_tree": [f'{"  " * (h["level"] - 1)}H{h["level"]}: {h["text"]}' for h in primary["headings"][:60]],
        "headings_total": len(primary["headings"]),
        "text_sample": primary["text"][:800],
        "internal_links_sample": [l["href"] for l in primary["internal_links"][:n]],
        "external_links_sample": [l["href"] for l in primary["external_links"][:n]],
        "images_missing_alt_sample": [i["src"] for i in primary["images"] if not i["alt"]][:n],
        "render_error": render_err if not rendered else None,
        "source_error": source_err,
    }

    full = {
        "script": SCRIPT, "fetched_at": _dt.datetime.now().astimezone().isoformat(),
        "url": url, "method": method, "summary": summary,
        "source": ({k: v for k, v in source.items() if k != "html"} | {"extraction": src_x, "html": source["html"]}) if source else None,
        "rendered": ({k: v for k, v in rendered.items() if k != "html"} | {"extraction": ren_x, "html": rendered["html"]}) if rendered else None,
    }
    path = write_full(out_dir, slug(urllib.parse.urlparse(base).netloc + urllib.parse.urlparse(base).path), full)

    if rendered:
        limits = ("Single headless Chromium render with no scrolling or clicks; content "
                  "loaded on scroll or interaction may be missing")
    else:
        limits = f"Source HTML only; rendering not verified ({render_err})"
    emit({"summary": summary, "full_data_path": path,
          "row_count": len(primary["internal_links"]) + len(primary["external_links"]),
          "source_limits": limits})


if __name__ == "__main__":
    main()
