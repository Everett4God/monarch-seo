#!/usr/bin/env python3
"""deliverable-check.py - the script step of Monarch's delivery check.

Reads a drafted deliverable (Markdown or plain text) and reports, as JSON:
  - banned words and phrases from references/writing-rules.md
  - em dashes
  - source lines with no date
  - numbers (percentages, figures like 12,400, positions) with no source named
  - a missing check block ("Checks:" line) or "Data sources" line

Usage:
  python3 -I checks/deliverable-check.py <draft.md>
  python3 -I checks/deliverable-check.py -          (read from stdin)
  python3 -I checks/deliverable-check.py <draft.md> --rules <writing-rules.md>

Exit code 0 when there are no errors (warnings allowed), 1 when there are.
Fenced code blocks and inline code are skipped. Standard library only.
"""

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RULES = REPO_ROOT / "references" / "writing-rules.md"

# Names that count as a source when they appear next to a number.
SOURCE_WORDS = [
    "source", "sources", "via", "according to", "per ", "operator-supplied",
    "search console", "gsc", "ga4", "google analytics", "semrush", "ahrefs",
    "screaming frog", "pagespeed", "psi", "crux", "chrome ux", "dataforseo",
    "firecrawl", "majestic", "export", "crawl", "log file", "wayback",
    "google business profile", "gbp",
]
MONTHS = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*"
DATE_RE = re.compile(r"\b(?:19|20)\d{2}\b|\b" + MONTHS + r"\.?\s+\d{1,2}\b", re.I)
METRIC_RE = re.compile(
    r"(?<![\w.])\d+(?:\.\d+)?\s?%"            # 12% or 3.4 %
    r"|(?<![\w.,])\d{1,3}(?:,\d{3})+(?![\d,])"  # 12,400
    r"|\bposition\s+\d+(?:\.\d+)?\b",         # position 8
    re.I,
)
SOURCE_LINE_RE = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*)?(?:data\s+)?sources?(?:\*\*)?\s*:", re.I)


def load_rules(path: Path):
    """Return (words, phrase_patterns) parsed from the writing rules file."""
    words, phrases = [], []
    if not path.exists():
        return words, phrases
    section = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("#"):
            low = line.lower()
            section = ("words" if "words to avoid" in low
                       else "phrases" if "phrases to never write" in low
                       else None)
            continue
        if section == "words" and line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            first = cells[0] if cells else ""
            if not first or first.lower() == "don't write" or set(first) <= set("-: "):
                continue
            if "(" in first:      # "optimize (as filler)": context-dependent, skip
                continue
            for w in first.split("/"):
                w = w.strip()
                if w:
                    words.append(w)
        elif section == "phrases" and line.startswith("-"):
            for q in re.findall(r'"([^"]+)"', line):
                pat = phrase_pattern(q)
                if pat:
                    phrases.append((q, pat))
    return words, phrases


def phrase_pattern(text: str):
    """Turn a rules phrase like 'When it comes to [X]...' into a regex."""
    t = text.strip().rstrip(".").strip()
    t = re.sub(r"\.\.\.$", "", t).strip()
    if not t:
        return None
    parts = re.split(r"\[[^\]]+\]", t)
    pieces = [re.escape(p.strip()) for p in parts]
    # placeholder becomes a short wildcard
    body = r"\s*.{1,60}?\s*".join(p for p in pieces if p) if len(parts) > 1 else re.escape(t)
    if len(re.sub(r"\\.", "x", body)) < 6:
        return None
    body = body.replace(r"\ ", r"\s+").replace("'", "['’]")
    return re.compile(r"(?<!\w)" + body, re.I)


def strip_code(lines):
    """Blank out fenced code blocks and inline code, keeping line numbers."""
    out, fenced = [], False
    for line in lines:
        if line.strip().startswith("```"):
            fenced = not fenced
            out.append("")
            continue
        out.append("" if fenced else re.sub(r"`[^`]*`", "", line))
    return out


def has_source(text: str) -> bool:
    low = text.lower()
    return any(w in low for w in SOURCE_WORDS)


def blocks(lines):
    """Yield (start_line, [lines]) for paragraphs and tables separated by blanks."""
    cur, start = [], 0
    for i, line in enumerate(lines, 1):
        if line.strip():
            if not cur:
                start = i
            cur.append(line)
        elif cur:
            yield start, cur
            cur = []
    if cur:
        yield start, cur


def check(text: str, rules_path: Path):
    issues = []

    def add(kind, severity, line, snippet):
        issues.append({"type": kind, "severity": severity, "line": line,
                       "text": snippet.strip()[:160]})

    raw_lines = text.splitlines()
    lines = strip_code(raw_lines)
    words, phrases = load_rules(rules_path)
    if not words and not phrases:
        add("rules_missing", "warn", 0, f"couldn't read writing rules at {rules_path}")

    # Writing rules
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        for w in words:
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?:s|d|ed|ing)?(?![\w-])", line, re.I):
                add("banned_word", "error", i, f"'{w}' in: {line}")
        for label, pat in phrases:
            if pat.search(line):
                add("banned_phrase", "error", i, f"'{label}' in: {line}")
        if "\u2014" in line:
            add("em_dash", "error", i, line)

    # Source lines need dates
    source_lines = [(i, l) for i, l in enumerate(lines, 1) if SOURCE_LINE_RE.match(l)]
    for i, l in source_lines:
        if not DATE_RE.search(l):
            add("source_without_date", "error", i, l)

    # Numbers need a source
    metric_total = 0
    doc_has_sources_line = any(re.match(r"^\s*(?:[-*]\s*)?(?:\*\*)?data sources?", l, re.I)
                               for l in lines)
    for start, blk in blocks(lines):
        joined = " ".join(blk)
        metrics = METRIC_RE.findall(joined)
        if not metrics:
            continue
        metric_total += len(metrics)
        is_table = all(l.strip().startswith("|") for l in blk)
        if is_table:
            header = blk[0].lower()
            # a source line right after the table counts too
            after = lines[start - 1 + len(blk):start - 1 + len(blk) + 3]
            if "source" not in header and not any(has_source(a) for a in after):
                add("table_numbers_without_source", "error", start,
                    f"table with {len(metrics)} figures and no Source column or source line: {blk[0]}")
        elif not has_source(joined):
            add("numbers_without_source", "error", start,
                f"{', '.join(metrics[:4])} with no source named: {blk[0]}")

    if metric_total and not doc_has_sources_line:
        add("data_sources_line_missing", "error", 0,
            "the draft has figures but no 'Data sources' line")
    if not any(re.match(r"^\s*(?:\*\*)?checks?(?:\*\*)?\s*:", l, re.I) for l in lines):
        add("check_block_missing", "warn", 0, "no 'Checks:' line at the end of the draft")

    errors = [x for x in issues if x["severity"] == "error"]
    return {
        "ok": not errors,
        "errors": len(errors),
        "warnings": len(issues) - len(errors),
        "figures_found": metric_total,
        "source_lines": len(source_lines),
        "issues": issues[:60],
        "truncated": len(issues) > 60,
        "rules_file": str(rules_path),
    }


def main(argv):
    args = argv[1:]
    rules = DEFAULT_RULES
    if "--rules" in args:
        k = args.index("--rules")
        rules = Path(args[k + 1])
        del args[k:k + 2]
    if len(args) != 1:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    if args[0] == "-":
        text = sys.stdin.read()
    else:
        p = Path(args[0])
        if not p.exists():
            print(json.dumps({"ok": False, "error": f"no such file: {p}"}))
            return 2
        text = p.read_text(encoding="utf-8", errors="replace")
    result = check(text, rules)
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
