#!/usr/bin/env python3
"""
Generate _Sidebar.md from wiki markdown files.
Reads all .md files, extracts headings, and creates a collapsible sidebar
using HTML5 <details>/<summary> tags.

Supports numbered files like: 3.0_Usage.md, 3.1_Usage---Advanced.md
- Number prefix stripped from title
- n.0 files become section headings with their subheadings
- n.n files become simple page links under the section
"""

import os
import re
from pathlib import Path
from collections import defaultdict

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
    anchor = heading_text.lower()
    anchor = re.sub(r'[^\w\s-]', '', anchor)  # Remove special chars
    anchor = re.sub(r'\s+', '-', anchor)       # Spaces to dashes
    anchor = re.sub(r'-+', '-', anchor)        # Collapse multiple dashes
    return anchor.strip('-')


def extract_headings(filepath: Path, max_level: int = 3) -> list[tuple[int, str]]:
    """Extract headings from a markdown file up to max_level. Returns [(level, text), ...]"""
    headings = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            match = re.match(r'^(#{1,6})\s+(.+)$', line.strip())
            if match:
                level = len(match.group(1))
                if level <= max_level:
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

    # Parse all files
    parsed_files = []
    for md_file in md_files:
        sort_key, major, minor, link_name, base_name = parse_filename(md_file.name)
        parsed_files.append((sort_key, major, minor, link_name, base_name, md_file))

    # Separate unnumbered and numbered files
    unnumbered = sorted(
        [p for p in parsed_files if p[0] is None],
        key=lambda x: x[3]
    )
    numbered = sorted(
        [p for p in parsed_files if p[0] is not None],
        key=lambda x: x[0]
    )

    # Group numbered files by major number
    sections = defaultdict(list)
    for item in numbered:
        major = item[1]
        sections[major].append(item)

    # Process unnumbered files (Home.md, etc.) - each gets its own section
    for sort_key, major, minor, link_name, base_name, md_file in unnumbered:
        title = filename_to_title(base_name)

        output_lines.append("<details>")
        output_lines.append(f"<summary><strong>{title}</strong></summary>")
        output_lines.append("")

        headings = extract_headings(md_file)
        for level, text in headings:
            anchor = heading_to_anchor(text)
            indent = "  " * (level - 1)
            output_lines.append(f"{indent}- [{text}]({link_name}#{anchor})")

        output_lines.append("")
        output_lines.append("</details>")
        output_lines.append("")

    # Process numbered sections
    for major in sorted(sections.keys()):
        section_files = sections[major]

        # Find the n.0 file (section header)
        header_file = None
        sub_files = []
        for item in section_files:
            if item[2] == 0:  # minor == 0
                header_file = item
            else:
                sub_files.append(item)

        if header_file is None:
            continue  # Skip sections without a header file

        sort_key, maj, minor, link_name, base_name, md_file = header_file
        section_title = filename_to_title(base_name)

        output_lines.append("<details>")
        output_lines.append(f"<summary><strong>{section_title}</strong></summary>")
        output_lines.append("")

        # Add headings from the n.0 file
        headings = extract_headings(md_file, max_level=2)
        for level, text in headings:
            anchor = heading_to_anchor(text)
            indent = "  " * (level - 1)
            output_lines.append(f"{indent}- [{text}]({link_name}#{anchor})")

        # Add sub-files (n.1, n.2, etc.) as simple page links
        for sort_key, maj, minor, sub_link, sub_base, sub_md in sub_files:
            sub_title = filename_to_title(sub_base)
            # Link to first heading anchor for cleaner navigation
            sub_headings = extract_headings(sub_md, max_level=1)
            if sub_headings:
                anchor = heading_to_anchor(sub_headings[0][1])
                output_lines.append(f"- [{sub_title}]({sub_link}#{anchor})")
            else:
                output_lines.append(f"- [{sub_title}]({sub_link})")

        output_lines.append("")
        output_lines.append("</details>")
        output_lines.append("")

    # Remove trailing empty line
    while output_lines and output_lines[-1] == "":
        output_lines.pop()

    return "\n".join(output_lines)


if __name__ == "__main__":
    sidebar_content = generate_sidebar()
    print(sidebar_content)

    # Write to file
    output_path = WIKI_DIR / "_Sidebar.md"
    output_path.write_text(sidebar_content, encoding='utf-8')
    print(f"\n--- Written to {output_path} ---")
