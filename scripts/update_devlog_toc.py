"""
###############################################
# Program: update_devlog_toc.py               #
# Author: Quoc Bao Nguyen                     #
# Date created: DEC 31 2026                   #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""
import re
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DEVLOG = ROOT / "docs" / "journal" / "DEVLOG.md"

TOC_START = "<!-- DEVLOG_TOC_START -->"
TOC_END = "<!-- DEVLOG_TOC_END -->"

HISTORY_START = "<!-- DEVLOG_HISTORY_START -->"
HISTORY_END = "<!-- DEVLOG_HISTORY_END -->"


def create_slug(title: str) -> str:
    """Convert a Markdown heading into a GitHub-style anchor."""
    title = title.lower()
    characters = []

    for char in title:
        category = unicodedata.category(char)

        # Keep letters, numbers, whitespace, hyphens and underscores.
        if category[0] not in ("P", "S") or char in "-_":
            characters.append(char)

    slug = "".join(characters)

    # Collapse consecutive whitespace into one hyphen.
    slug = re.sub(r"\s+", "-", slug.strip())

    return slug

def test_create_slug_with_em_dash(self):
    heading = "January 1, 2027 — Byte Vocabulary Representation Improved"

    expected = "january-1-2027-byte-vocabulary-representation-improved"

    assert create_slug(heading) == expected

def extract_headings(content: str) -> list[str]:
    """Extract development entry headings."""

    history_start = content.find(HISTORY_START)
    history_end = content.find(HISTORY_END)

    if history_start == -1 or history_end == -1:
        raise ValueError("Missing development history markers.")

    if history_end < history_start:
        raise ValueError("Development history markers are out of order.")

    history = content[
        history_start + len(HISTORY_START):history_end
    ]

    headings = []

    for line in history.splitlines():
        if line.startswith("### "):
            headings.append(line[4:].strip())

    return headings


def generate_toc(headings: list[str]) -> str:
    """Generate Markdown links with unique heading anchors."""

    lines = []
    used_slugs = {}

    for heading in headings:
        base_slug = create_slug(heading)

        count = used_slugs.get(base_slug, 0)
        used_slugs[base_slug] = count + 1

        slug = base_slug if count == 0 else f"{base_slug}-{count}"

        lines.append(f"- [{heading}](#{slug})")

    return "\n".join(lines)


def update_devlog() -> None:
    """Replace the marked Table of Contents section."""

    content = DEVLOG.read_text(encoding="utf-8")

    toc_start = content.find(TOC_START)
    toc_end = content.find(TOC_END)

    if toc_start == -1 or toc_end == -1:
        raise ValueError("Missing Table of Contents markers.")

    if toc_end < toc_start:
        raise ValueError("Table of Contents markers are out of order.")

    headings = extract_headings(content)
    toc = generate_toc(headings)

    replacement = (
        TOC_START
        + "\n"
        + toc
        + "\n"
        + TOC_END
    )

    updated_content = (
        content[:toc_start]
        + replacement
        + content[toc_end + len(TOC_END):]
    )

    DEVLOG.write_text(updated_content, encoding="utf-8")

    print(f"DEVLOG TOC updated: {len(headings)} entries.")


if __name__ == "__main__":
    update_devlog()
