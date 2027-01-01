"""
###############################################
# Program: update_readme_tree.py              #
# Author: Quoc Bao Nguyen                     #
# Date created: DEC 31 2026                   #
# Last modified date: JAN 1 2027              #
# Last modified by: Quoc Bao Nguyen           #
###############################################
"""
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

START_MARKER = "<!-- PROJECT_TREE_START -->"
END_MARKER = "<!-- PROJECT_TREE_END -->"


def get_tracked_files() -> list[str]:
    """Retrieve files tracked by Git."""

    result = subprocess.run(
        ["git", "ls-files"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )

    return [
        line
        for line in result.stdout.splitlines()
        if line.strip()
    ]


def build_tree(files: list[str]) -> dict:
    """Build a nested dictionary representing the directory structure."""

    tree = {}

    for file_path in files:
        current = tree
        parts = Path(file_path).parts

        for part in parts:
            current = current.setdefault(part, {})

    return tree


def format_tree(tree: dict, prefix: str = "") -> list[str]:
    """Convert the directory structure into readable tree characters."""

    lines = []

    entries = sorted(
        tree.items(),
        key=lambda item: (not bool(item[1]), item[0].lower()),
    )

    for index, (name, children) in enumerate(entries):
        is_last = index == len(entries) - 1

        connector = "└── " if is_last else "├── "

        lines.append(prefix + connector + name)

        if children:
            extension = "    " if is_last else "│   "
            lines.extend(
                format_tree(children, prefix + extension)
            )

    return lines


def update_readme() -> None:
    """Replace the README project-tree section."""

    files = get_tracked_files()
    tree = build_tree(files)

    generated_tree = "\n".join(
        ["IFVN-SI/", *format_tree(tree)]
    )

    readme_content = README.read_text(encoding="utf-8")

    if START_MARKER not in readme_content:
        raise ValueError("Missing project tree start marker.")

    if END_MARKER not in readme_content:
        raise ValueError("Missing project tree end marker.")

    start = readme_content.index(START_MARKER)
    end = readme_content.index(END_MARKER) + len(END_MARKER)

    replacement = (
        START_MARKER
        + "\n```text\n"
        + generated_tree
        + "\n```\n"
        + END_MARKER
    )

    updated_content = (
        readme_content[:start]
        + replacement
        + readme_content[end:]
    )

    README.write_text(
        updated_content,
        encoding="utf-8",
    )

    print("README project tree updated successfully.")


if __name__ == "__main__":
    update_readme()