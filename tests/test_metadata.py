import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_pages


def test_every_page_is_mobile_ready():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        assert 'name="viewport"' in text, page
        assert "width=device-width" in text, page


def test_every_page_declares_a_language():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        assert 'lang="fa"' in text or 'lang="en"' in text, page


def test_every_page_has_a_description():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        assert 'name="description"' in text, page


def test_narratives_declare_open_graph_metadata():
    for page in check_pages.pages()[1:]:
        text = page.read_text(encoding="utf-8", errors="replace")
        assert 'property="og:title"' in text, page
