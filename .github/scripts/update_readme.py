"""Auto-update README.md (The Mysteries table + Credits) and mysteries/INDEX.md."""

from __future__ import annotations

import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
INDEX = ROOT / "mysteries" / "INDEX.md"
SOURCES = ROOT / "sources.md"
MYSTERIES_DIR = ROOT / "mysteries"

STATUS_ORDER = {"Open": 0, "Partly solved": 1, "Solved": 2}


def parse_mystery(path: pathlib.Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = path.stem
    status = "Open"
    updated = "1970-01-01"
    summary = ""

    for line in lines:
        if line.startswith("# ") and title == path.stem:
            title = line[2:].strip()
        if "Status:" in line:
            m_status = re.search(r"Status:\s*\*\*([^*]+)\*\*", line)
            if m_status:
                status = m_status.group(1).strip()
            m_upd = re.search(r"Updated\s+(\d{4}-\d{2}-\d{2})", line)
            if m_upd:
                updated = m_upd.group(1).strip()

    # First non-empty paragraph after metadata blockquote
    in_body = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith(">"):
            in_body = True
            continue
        if in_body and stripped and not stripped.startswith("#"):
            summary = stripped
            break

    return {
        "file": f"mysteries/{path.name}",
        "title": title,
        "status": status,
        "updated": updated,
        "summary": summary,
    }


def build_mysteries_table(entries: list[dict[str, str]]) -> str:
    rows = ["| Mystery | Status | In short |", "|---|---|---|"]
    for e in entries:
        rows.append(f"| [{e['title']}]({e['file']}) | {e['status']} | {e['summary']} |")
    return "\n".join(rows)


def build_index_table(entries: list[dict[str, str]]) -> str:
    rows = ["| # | Mystery | Status | Updated | Summary |", "|---|---|---|---|---|"]
    for i, e in enumerate(entries, start=1):
        # INDEX.md lives inside mysteries/, so its links are relative to that folder
        link = e["file"].removeprefix("mysteries/")
        rows.append(
            f"| {i} | [{e['title']}]({link}) | {e['status']} | {e['updated']} | {e['summary']} |"
        )
    return "\n".join(rows)


def parse_sources_and_contributors() -> tuple[list[str], list[str], list[str]]:
    primary: list[str] = []
    guides: list[str] = []
    if SOURCES.exists():
        for line in SOURCES.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or line.startswith("| #") or line.startswith("|---"):
                continue
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) < 7:
                continue
            name, url, platform, _, _, kind = parts[1], parts[2], parts[3], parts[4], parts[5], parts[6]
            if "Weak" in kind:
                continue
            m_url = re.search(r"\((https?://[^)]+)\)", url)
            href = m_url.group(1) if m_url else url.strip()
            if href.startswith("http"):
                entry = f"**[{name}]({href})** ({platform})"
            else:
                entry = f"**{name}** ({platform})"
            if "Primary" in kind:
                primary.append(entry)
            else:
                guides.append(entry)

    contributors: list[str] = []
    try:
        out = subprocess.check_output(
            ["git", "log", "--format=%an"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        )
        seen: set[str] = set()
        for author in out.splitlines():
            author = author.strip()
            if author and author not in seen and "github-actions" not in author.lower():
                seen.add(author)
                contributors.append(author)
    except Exception:
        pass

    return primary, guides, contributors


def build_credits() -> str:
    primary, guides, contributors = parse_sources_and_contributors()
    lines = [
        "This archive is built from community discoveries, clips and confirmations.",
        "",
        "### Community & Primary Finders",
        *(f"- {item}" for item in primary),
        "",
        "### Guides, Wikis & Editorial Sources",
        *(f"- {item}" for item in guides),
    ]
    if contributors:
        lines.extend(["", "### Repository Contributors", *(f"- {c}" for c in contributors)])
    return "\n".join(lines)


def replace_block(text: str, marker: str, body: str) -> str:
    start = f"<!-- {marker}:START -->"
    end = f"<!-- {marker}:END -->"
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    replacement = f"{start}\n{body}\n{end}"
    if pattern.search(text):
        return pattern.sub(replacement, text, count=1)
    return text


def main() -> None:
    entries = [
        parse_mystery(p)
        for p in sorted(MYSTERIES_DIR.glob("*.md"))
        if p.name != "INDEX.md"
    ]
    entries.sort(
        key=lambda e: (
            STATUS_ORDER.get(e["status"], 99),
            -int(e["updated"].replace("-", "")),
            e["title"].lower(),
        )
    )

    readme_text = README.read_text(encoding="utf-8")
    readme_text = replace_block(readme_text, "MYSTERIES", build_mysteries_table(entries))
    readme_text = replace_block(readme_text, "CREDITS", build_credits())
    README.write_text(readme_text, encoding="utf-8")

    if INDEX.exists():
        index_lines = ["# The Mysteries", "", build_index_table(entries), ""]
        INDEX.write_text("\n".join(index_lines), encoding="utf-8")


if __name__ == "__main__":
    main()
