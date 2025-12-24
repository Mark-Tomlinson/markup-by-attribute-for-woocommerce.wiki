#!/usr/bin/env python3
"""
Generate _Sidebar.md from wiki markdown files.
Reads all .md files, extracts headings, and creates a nested sidebar.

Supports numbered files like: 3.0_Usage.md, 3.1_Usage---Advanced.md
- Number prefix stripped from title
- Section headings inserted when major number changes
"""

import os
import re
from pathlib import Path

# WIKI_DIR = Path(".wiki")
WIKI_DIR = Path("")
EXCLUDE_FILES = {"_Sidebar.md", "_Footer.md"}


def parse_filename(filename: str) -> tuple[float | None, int | None, int | None, str, str]:
    """
    Parse filename into (sort_key, major, minor, link_name, base_name).

    Examples:
        "3.0_Usage.md" -> (3.0, 3, 0, "3.0_Usage", "Usage")
        "3.1_Usage---Advanced.md" -> (3.1, 3, 1, "3.1_Usage---Advanced", "Usage---Advanced")
        "Home.md" -> (None, None, None, "Home", "Home")
    """
    link_name = filename.replace(".md", "")

    # Check for numbered prefix like "3.0_" or "3.1_"
    match = re.match(r'^(\d+)\.(\d+)_(.+)$', link_name)
    if match:
        major = int(match.group(1))
        minor = int(match.group(2))
        sort_key = float(f"{major}.{minor}")
        base_name = match.group(3)
        return (sort_key, major, minor, link_name, base_name)
    else:
        return (None, None, None, link_name, link_name)


def filename_to_title(base_name: str) -> str:
    """Convert base name to title: dashes to spaces, title case."""
    name = base_name.replace("---", "\x00")  # Placeholder for triple dash
    name = name.replace("-", " ")             # Single dashes become spaces
    name = name.replace("\x00", " - ")        # Restore triple dash as spaced dash
    return name.title()


def heading_to_anchor(heading_text: str) -> str:
    """Convert heading text to GitHub-style anchor."""
    # Lowercase, replace spaces with dashes, remove special chars
    anchor = heading_text.lower()
    anchor = re.sub(r'[^\w\s-]', '', anchor)  # Remove special chars
    anchor = re.sub(r'\s+', '-', anchor)       # Spaces to dashes
    anchor = re.sub(r'-+', '-', anchor)        # Collapse multiple dashes
    return anchor.strip('-')


def extract_headings(filepath: Path) -> list[tuple[int, str]]:
    """Extract all headings from a markdown file. Returns [(level, text), ...]"""
    headings = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            match = re.match(r'^(#{1,6})\s+(.+)$', line.strip())
            if match:
                level = len(match.group(1))
                text = match.group(2).strip()
                headings.append((level, text))
    return headings


def generate_sidebar():
    """Generate sidebar content from wiki files."""
    output_lines = []

    # Get all .md files except exclusions
    md_files = [
        f for f in WIKI_DIR.iterdir()
        if f.suffix == ".md" and f.name not in EXCLUDE_FILES
    ]

    # Parse and sort files
    parsed_files = []
    for md_file in md_files:
        sort_key, major, minor, link_name, base_name = parse_filename(md_file.name)
        parsed_files.append((sort_key, major, minor, link_name, base_name, md_file))

    # Sort: unnumbered files first (by name), then numbered files by number
    unnumbered = sorted(
        [p for p in parsed_files if p[0] is None],
        key=lambda x: x[3]  # sort by link_name
    )
    numbered = sorted(
        [p for p in parsed_files if p[0] is not None],
        key=lambda x: x[0]  # sort by sort_key
    )

    # Process unnumbered files (Home.md) - gets H1 heading
    for sort_key, major, minor, link_name, base_name, md_file in unnumbered:
        title = filename_to_title(base_name)
        output_lines.append(f"# [{title}]({link_name})")
        output_lines.append("")

        headings = extract_headings(md_file)
        for level, text in headings:
            anchor = heading_to_anchor(text)
            # Shift indent left by 1 level since page is now the heading
            indent = "  " * (level - 1)
            output_lines.append(f"{indent}- [{text}]({link_name}#{anchor})")

    # Process numbered files
    for sort_key, major, minor, link_name, base_name, md_file in numbered:
        title = filename_to_title(base_name)
        headings = extract_headings(md_file)

        if minor == 0:
            # n.0 files become H2 section headings
            output_lines.append("")
            output_lines.append(f"## [{title}]({link_name})")
            output_lines.append("")

            # Subheadings shift left by 1 level
            for level, text in headings:
                anchor = heading_to_anchor(text)
                indent = "  " * (level - 1)
                output_lines.append(f"{indent}- [{text}]({link_name}#{anchor})")
        else:
            # n.n files (n > 0) are bullet points under the section
            output_lines.append(f"- [{title}]({link_name})")

            # Subheadings indented under the bullet
            for level, text in headings:
                anchor = heading_to_anchor(text)
                indent = "  " * level
                output_lines.append(f"{indent}- [{text}]({link_name}#{anchor})")

    return "\n".join(output_lines)


if __name__ == "__main__":
    sidebar_content = generate_sidebar()
    print(sidebar_content)

    # Optionally write to file:
    # output_path = WIKI_DIR / "_Sidebar.md"
    # output_path.write_text(sidebar_content, encoding='utf-8')
    # print(f"\nWritten to {output_path}")
