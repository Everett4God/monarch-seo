#!/usr/bin/env python3
"""
Generate SETUP-projects.md for Claude Desktop Projects.

Reads SETUP.md (the base) and each SKILL.md, then produces a single
file with all skill logic inlined as behavioral instructions. This is
the Projects-compatible version - no .claude/skills/ directory needed.

Usage:
    python3 build/generate-projects-setup.py

Output:
    SETUP-projects.md in the repo root
"""

import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / ".claude" / "skills"
SETUP_SRC = REPO_ROOT / "SETUP.md"
SETUP_OUT = REPO_ROOT / "SETUP-projects.md"
CLAUDE_MD = REPO_ROOT / "CLAUDE.md"

# Skill ordering and display names - controls output section order
SKILL_MAP = [
    # Core
    ("core", "Core Skills", [
        ("bulletproof", "Bulletproof - Claim Verification"),
        ("search-status", "Search Status - Freshness Verification"),
        ("monarch-tasks", "Monarch Tasks - Weekly Maintenance"),
        ("feed-update", "Feed Update - Article Ingestion"),
        ("page-reader", "Page Reader - Visual Page Analysis"),
        ("writing-style", "Writing Style - Anti-AI Quality Rules"),
        ("unslopify", "Unslopify - Deliverable Cleanup"),
        ("monarch-help", "Monarch Help - Capability Guide"),
        ("monarch", "Monarch - Skill Launcher"),
        ("monarch-update", "Monarch Update - Pull Latest Version"),
        ("monarch-schedule", "Monarch Schedule - Automated SEO Tasks"),
    ]),
    # Technical
    ("technical", "Technical Skills", [
        ("gsc-regex", "GSC Regex Builder"),
        ("schema-generator", "Schema Markup Generator"),
        ("screaming-frog-reader", "Screaming Frog Export Reader"),
        ("technical-audit", "Technical SEO Audit"),
        ("redirect-mapper", "Redirect Mapper"),
        ("backlink-analysis", "Backlink Analysis"),
        ("log-file-analysis", "Log File Analysis"),
        ("hreflang", "International SEO / Hreflang"),
    ]),
    # Content
    ("content", "Content Skills", [
        ("keyword-research", "Keyword Research & Mapping"),
        ("serp-analysis", "SERP Analysis"),
        ("competitor-analysis", "Competitor Analysis"),
        ("content-brief", "Content Brief"),
        ("content-gap", "Content Gap Analysis"),
        ("title-meta-optimizer", "Title & Meta Description Optimizer"),
        ("internal-linking", "Internal Linking"),
        ("cannibalization-audit", "Cannibalization Audit"),
        ("local-seo", "Local SEO"),
    ]),
    # Reporting
    ("reporting", "Reporting Skills", [
        ("monthly-report", "Monthly Report"),
        ("seo-news-brief", "SEO News Brief"),
        ("seo-report", "SEO Report"),
        ("algorithm-update", "Algorithm Update Briefing"),
    ]),
    # Aggregation
    ("aggregation", "Data & Aggregation Skills", [
        ("tool-setup", "Tool Setup"),
        ("template-learn", "Template Learn"),
    ]),
]


def read_file(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8")
    return ""


def expand_includes(text: str) -> str:
    """Inline files named by <!-- include: path --> markers (path from repo root).

    Claude Code loads these files through CLAUDE.md imports; Projects has no
    imports, so the generator copies their text in place.
    """
    def _inline(m):
        inc = REPO_ROOT / m.group(1).strip()
        body = read_file(inc)
        if body.startswith("# "):
            body = body.split("\n", 1)[1] if "\n" in body else ""
        # Drop the preamble (how Claude Code loads the file); keep the rules
        idx = body.find("\n#")
        if idx != -1:
            body = body[idx:]
        return body.strip()
    return re.sub(r"<!--\s*include:\s*([^>]+?)\s*-->", _inline, text)


def strip_frontmatter(text: str) -> str:
    """Remove YAML frontmatter (--- ... ---) from skill files."""
    if text.startswith("---"):
        end = text.find("---", 3)
        if end != -1:
            text = text[end + 3:].lstrip("\n")
    return text


def strip_helper_scripts(text: str) -> str:
    """Drop helper-script sections and references (docs/helper-scripts.md).

    Claude Desktop Projects can't run local scripts, so the skills' fallback
    behavior is what Projects users get.
    """
    # Whole "Helper script(s)" sections, at any heading level from ## to ####
    text = re.sub(
        r"^(#{2,4}) Helper scripts?\b.*?(?=^#{2,4} |^---|\Z)",
        "",
        text,
        flags=re.DOTALL | re.MULTILINE,
    )
    # Inline pointers such as "Run monthly-report's `gsc-export-parser.py` on it first"
    text = re.sub(
        r"[.;]?\s*(?:For a\s+GSC export, r|R)un monthly-report's\s+`gsc-export-parser\.py`"
        r"\s+on\s+it\s+first\s+\(see\s+`docs/helper-scripts\.md`\)",
        "",
        text,
    )
    # List items and sentences that only point at a helper script
    text = re.sub(r"\. Its\s+`fetch-page\.py` helper.*?schema_blocks` when there was no render\)", "",
                  text, flags=re.DOTALL)
    def _drop_item(m):
        return "" if re.search(r"(?:fetch-page|wayback-fetch)\.py", m.group(0)) else m.group(0)
    text = re.sub(r"^- [^\n]*(?:\n {2,}[^\n]*)*\n?", _drop_item, text, flags=re.MULTILINE)
    text = re.sub(r"\. Run `parse-sf-export\.py` \(screaming-frog-reader\) on CSVs", "", text)
    text = re.sub(r"page-reader's `psi-fetch\.py` and `crux-fetch\.py`\s*\n\(`\.claude/skills/page-reader/scripts/`\),",
                  "PageSpeed Insights and CrUX data,", text)
    return text


def condense_skill(text: str, compact: bool = False) -> str:
    """Condense a SKILL.md for inline inclusion.

    Keeps the essential behavioral rules and process steps.
    Removes verbose examples, ASCII diagrams, and redundant headers.
    Bumps all headings down so skill internals don't clash with the
    document's heading hierarchy (## → #####, ### → ######).

    When compact=True, aggressively strips output format examples,
    template code blocks, and verbose tables to fit within Projects
    character limits.
    """
    text = strip_frontmatter(text)

    # Remove the top-level H1 (we add our own heading)
    text = re.sub(r"^# .+\n+", "", text)

    # Remove "Check connectors" sections (Projects users won't have MCPs)
    # but keep the export fallback info
    text = re.sub(
        r"### \d+\. Check connectors.*?(?=\n### \d+\.|\n## |\n---|\Z)",
        "",
        text,
        flags=re.DOTALL,
    )

    # Remove helper-script instructions: Projects can't run local scripts
    text = strip_helper_scripts(text)

    # Remove standalone "## Connectors" sections
    text = re.sub(
        r"## Connectors\n.*?(?=\n## |\n---|\Z)",
        "",
        text,
        flags=re.DOTALL,
    )

    if compact:
        # Drop pointers to Claude Code file loading; Projects inlines the rules
        text = re.sub(
            r"The rules live in `references/writing-rules\.md`.*?\n\n",
            "",
            text,
            flags=re.DOTALL,
        )

        # Shorten each skill's "Data check (runs first)" block to its data
        # line. The full procedure is in the Reference Rules section.
        text = re.sub(
            r"## Data check \(runs first\)\n.*?\n(Data this skill uses: [^\n]+)\n",
            r"**Data check first** (see Reference Rules). \1\n",
            text,
            flags=re.DOTALL,
        )

        # Strip "## Output format" sections - these are examples, not rules.
        text = re.sub(
            r"## Output format\n.*?(?=\n## |\Z)",
            "",
            text,
            flags=re.DOTALL,
        )

        # Strip "## Lite mode" sections - covered by global lite mode rules
        text = re.sub(
            r"## Lite mode\n.*?(?=\n## |\Z)",
            "",
            text,
            flags=re.DOTALL,
        )

        # Strip "## Trigger" / "## When to use" - the model can infer from
        # the skill description in the heading
        text = re.sub(
            r"## (?:Trigger|When to use)\n.*?(?=\n## |\Z)",
            "",
            text,
            flags=re.DOTALL,
        )

        # Strip "## Inputs" sections - the model adapts to whatever data
        # format the user provides; listing accepted formats is guidance
        # that takes ~1-2K per skill
        text = re.sub(
            r"## Inputs\n.*?(?=\n## |\Z)",
            "",
            text,
            flags=re.DOTALL,
        )

        # Strip ALL code blocks - in compact mode, the process descriptions
        # and rules carry the behavior; code-block templates are examples
        text = re.sub(r"```[\s\S]*?```", "", text)

        # Strip repeated table rows - keep header + separator + first 2 data rows
        def _truncate_table(m):
            lines = m.group(0).strip().split("\n")
            if len(lines) > 5:
                return "\n".join(lines[:5]) + "\n| ... | ... |\n"
            return m.group(0)
        text = re.sub(
            r"(?:^\|.+\|$\n){4,}",
            _truncate_table,
            text,
            flags=re.MULTILINE,
        )

        # Strip "**Full mode:**" and "**Lite mode:**" labeled sections within
        # output format blocks (catches inline variants)
        text = re.sub(
            r"\*\*Full mode:\*\*\n.*?(?=\*\*Lite mode:\*\*|\n## |\n---|\Z)",
            "",
            text,
            flags=re.DOTALL,
        )
        text = re.sub(
            r"\*\*Lite mode:\*\*\n.*?(?=\n## |\n---|\Z)",
            "",
            text,
            flags=re.DOTALL,
        )

    # Bump headings: ## → #####, ### → ###### (keeps them under #### skill name)
    # Process longer prefixes first to avoid double-bumping
    text = re.sub(r"^### ", "###### ", text, flags=re.MULTILINE)
    text = re.sub(r"^## ", "##### ", text, flags=re.MULTILINE)

    # Collapse multiple blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def extract_core_seo_concepts(claude_md: str) -> str:
    """Extract the core SEO concepts section from CLAUDE.md."""
    match = re.search(
        r"(## Core SEO concepts.*?)(?=\n## )",
        claude_md,
        flags=re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def extract_sourcing_standards(claude_md: str) -> str:
    """Extract sourcing standards from CLAUDE.md."""
    match = re.search(
        r"(## Sourcing standards.*?)(?=\n## )",
        claude_md,
        flags=re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def extract_template_system(claude_md: str) -> str:
    """Extract template system section from CLAUDE.md."""
    match = re.search(
        r"(## Template system.*?)(?=\n## )",
        claude_md,
        flags=re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def extract_export_fallback(claude_md: str) -> str:
    """Extract export fallback section from CLAUDE.md."""
    match = re.search(
        r"(## Export fallback.*?)(?=\n## )",
        claude_md,
        flags=re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def extract_writing_quality(claude_md: str) -> str:
    """Extract writing quality section from CLAUDE.md, minus its @import line.

    The imported rules are inlined in the Writing Style skill section instead.
    """
    match = re.search(
        r"(## Writing quality.*?)(?=\n## )",
        claude_md,
        flags=re.DOTALL,
    )
    if not match:
        return ""
    text = re.sub(r"^@\S+\n", "", match.group(1), flags=re.MULTILINE)
    text = text.replace(
        "The rules above load from `references/writing-rules.md` at the start of every\n"
        "session, so they apply to every reply whether or not the `writing-style` skill\n"
        "runs. The skill adds feedback capture.",
        "The writing rules are in the Writing Style section above. They apply to every\n"
        "reply, not only when that skill is named.",
    )
    return text.strip()


def projects_data_check(claude_md: str) -> str:
    """Data check for Projects: no MCP or scripts, so data comes from the chat."""
    text = extract_section(claude_md, "Data check (every data skill)")
    return re.sub(
        r"2\. For each one, check what's reachable.*?Use the first that works\.",
        "2. For each one, check what the operator has pasted or uploaded to the\n"
        "   chat or project files. Use web search for public data if it's on.",
        text,
        flags=re.DOTALL,
    )


def projects_delivery_check(claude_md: str) -> str:
    """Delivery check for Projects: scripts can't run, so step 3 is dropped."""
    text = extract_section(claude_md, "Delivery check (every deliverable)")
    text = re.sub(r"3\. \*\*Script check\.\*\*.*?(?=4\. \*\*Check block)", "", text, flags=re.DOTALL)
    text = text.replace("4. **Check block.**", "3. **Check block.**")
    text = re.sub(r"\s*In Claude Desktop Projects, step 3 is skipped[^.]*\.", "", text)
    return text.strip()


def extract_section(claude_md: str, heading: str) -> str:
    """Extract one ## section of CLAUDE.md by its heading text."""
    match = re.search(
        r"(## " + re.escape(heading) + r".*?)(?=\n## |\Z)",
        claude_md,
        flags=re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def build_skill_sections(compact: bool = False) -> str:
    """Build the inlined skill instruction sections."""
    sections = []

    for category_key, category_name, skills in SKILL_MAP:
        category_skills = []

        for skill_path, display_name in skills:
            skill_file = SKILLS_DIR / skill_path / "SKILL.md"
            if not skill_file.exists():
                category_skills.append(
                    f"#### {display_name}\n\n"
                    f"*Not yet built - placeholder for future development.*\n"
                )
                continue

            content = expand_includes(read_file(skill_file))
            condensed = condense_skill(content, compact=compact)

            category_skills.append(
                f"#### {display_name}\n\n{condensed}\n"
            )

        section = f"### {category_name}\n\n" + "\n---\n\n".join(category_skills)
        sections.append(section)

    return "\n\n---\n\n".join(sections)


def build_projects_setup(compact: bool = False) -> str:
    """Assemble the full SETUP-projects.md."""
    setup_src = read_file(SETUP_SRC)
    claude_md = read_file(CLAUDE_MD)

    # Extract the client info and style sections from SETUP.md
    # (everything before "## Agent: Monarch")
    client_section_match = re.search(
        r"(---\n\n## Your Client.*?)(?=## Agent: Monarch)",
        setup_src,
        flags=re.DOTALL,
    )
    client_section = client_section_match.group(1).strip() if client_section_match else ""

    # Extract the persona/agent identity section
    agent_section_match = re.search(
        r"(## Agent: Monarch.*?)(?=## What you can do)",
        setup_src,
        flags=re.DOTALL,
    )
    agent_section = agent_section_match.group(1).strip() if agent_section_match else ""

    # Build the output
    output_parts = [
        "# Monarch SEO - Project Instructions",
        "",
        "This file was generated by `build/generate-projects-setup.py` from the",
        "Monarch SEO skill files. Do not edit this file directly - edit the source",
        "SKILL.md files and re-run the generator.",
        "",
        f"Generated: {__import__('datetime').date.today().isoformat()}",
        "",
        "For a step-by-step walkthrough, see the interactive setup guide:",
        "https://everett4god.com/monarch-seo/setup",
        "",
        "Copy everything below this line into your Claude Desktop project instructions.",
        "",
        "---",
        "",
        client_section,
        "",
        "---",
        "",
        agent_section,
        "",
        "---",
        "",
        "## Skill Instructions",
        "",
        "The following sections define how to handle each type of task. When the user",
        "asks for something that matches a skill, follow that skill's instructions.",
        "These are behavioral rules - follow them as written.",
        "",
        "When a skill references another skill (e.g., \"use page-reader\"), follow",
        "that skill's instructions inline - they are all in this document.",
        "",
        "When a skill mentions connectors or MCP tools, those apply to Claude Code",
        "setups. In Projects, use the export fallback: ask the user to paste or",
        "upload the data. Every skill accepts manual data input.",
        "",
        build_skill_sections(compact=compact),
        "",
        "---",
        "",
        "## Reference Rules",
        "",
        ("*(Core SEO concepts: see the Agent section above.)*"
         if "**Ranking / position**" in agent_section
         else extract_core_seo_concepts(claude_md) or "*(See CLAUDE.md for core SEO concepts)*"),
        "",
        extract_sourcing_standards(claude_md) or "",
        "",
        extract_writing_quality(claude_md) or "",
        "",
        projects_data_check(claude_md),
        "",
        projects_delivery_check(claude_md),
        "",
        extract_export_fallback(claude_md) or "",
        "",
        extract_template_system(claude_md) or "",
        "",
        "---",
        "",
        "## Templates",
        "",
        "If the user has added template files to this project, use them as the output",
        "scaffold for the matching skill. When asked to produce a deliverable and no",
        "blueprint exists, ask: \"Do you have an existing template or a past example I",
        "can learn from?\" Only fall back to the built-in format if the user says there",
        "is no existing template.",
    ]

    return "\n".join(output_parts) + "\n"


def main():
    compact = "--compact" in sys.argv

    # First pass: generate full version
    output = build_projects_setup(compact=compact)
    char_count = len(output)

    # Auto-compact: if full version exceeds limit and --compact wasn't
    # already set, regenerate in compact mode automatically
    if char_count > 200_000 and not compact:
        print(f"  Full version: {char_count:,} chars (over 200K limit)")
        print(f"  Auto-compacting...")
        compact = True
        output = build_projects_setup(compact=True)
        char_count = len(output)

    SETUP_OUT.write_text(output, encoding="utf-8")

    # Stats
    line_count = output.count("\n")
    skill_count = sum(
        1 for _, _, skills in SKILL_MAP
        for skill_path, _ in skills
        if (SKILLS_DIR / skill_path / "SKILL.md").exists()
    )
    empty_count = sum(
        1 for _, _, skills in SKILL_MAP
        for skill_path, _ in skills
        if not (SKILLS_DIR / skill_path / "SKILL.md").exists()
    )

    mode = "compact" if compact else "full"
    print(f"Generated: {SETUP_OUT.relative_to(REPO_ROOT)} ({mode})")
    print(f"  {line_count:,} lines, {char_count:,} characters")
    print(f"  {skill_count} skills inlined, {empty_count} placeholders")
    print()

    if char_count > 200_000:
        print(f"  WARNING: {char_count:,} chars still exceeds ~200K limit even in compact mode.")
        print(f"  Skills may need manual trimming.")
    elif char_count > 150_000:
        print(f"  NOTE: {char_count:,} chars is large. Monitor for context issues.")
    else:
        print(f"  Size is within comfortable range for Projects.")


if __name__ == "__main__":
    main()
