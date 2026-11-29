import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_pages


def test_there_are_eleven_pages():
    assert len(check_pages.pages()) == 11


def test_every_page_declares_its_encoding_and_language():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        assert "<html" in text, page
        assert "lang=" in text, page
        assert "charset" in text.lower(), page


def test_every_page_starts_with_a_doctype():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        assert text.lstrip().lower().startswith("<!doctype html"), page


def test_every_page_parses():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        parser = check_pages.parse(text)
        assert "html" in parser.tags, page
        assert "body" in parser.tags, page


def test_every_page_has_a_title():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        assert check_pages.title_of(text), page
