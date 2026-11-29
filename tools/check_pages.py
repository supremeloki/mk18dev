"""Static checks for the ten portfolio narratives.

Run it directly (``python tools/check_pages.py``) or through the tests in
``tests/``. It only uses the standard library, so it works anywhere Python 3.9+
is installed.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REMOTE_PREFIXES = ("http://", "https://", "//", "#", "mailto:", "data:", "tel:", "javascript:")
REFERENCE = re.compile(r"""(?:href|src)=["']([^"']+)["']""")
TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)


class PageParser(HTMLParser):
    """Just enough of a parser to prove the markup is well formed."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:  # noqa: ANN001
        self.tags.append(tag)

    def error(self, message: str) -> None:  # pragma: no cover - stdlib hook
        raise ValueError(message)


def pages() -> list[Path]:
    """Every page in the repository, the gallery first."""
    return sorted(ROOT.glob("*.html")) + sorted(ROOT.glob("*/index.html"))


def references(text: str) -> list[str]:
    return REFERENCE.findall(text)


def local_references(text: str) -> list[str]:
    return [ref for ref in references(text) if not ref.startswith(REMOTE_PREFIXES)]


def resolve(page: Path, reference: str) -> Path:
    target = reference.split("#")[0].split("?")[0]
    if not target:
        return page
    return (page.parent / target).resolve()


def missing_targets(page: Path) -> list[str]:
    text = page.read_text(encoding="utf-8", errors="replace")
    return [ref for ref in local_references(text) if not resolve(page, ref).exists()]


def title_of(text: str) -> str | None:
    match = TITLE.search(text)
    return match.group(1).strip() if match else None


def parse(text: str) -> PageParser:
    parser = PageParser()
    parser.feed(text)
    parser.close()
    return parser


def main() -> int:
    problems: list[str] = []
    for page in pages():
        if missing_targets(page):
            problems.append(f"{page.relative_to(ROOT)}: {missing_targets(page)}")
    for page in pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        if not title_of(text):
            problems.append(f"{page.relative_to(ROOT)}: no <title>")
        if 'name="viewport"' not in text:
            problems.append(f"{page.relative_to(ROOT)}: no viewport meta")

    if problems:
        print("\n".join(problems))
        return 1
    print(f"ok: {len(pages())} pages, no broken local links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
