import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_pages


def test_no_page_has_a_broken_local_link():
    broken = {
        str(page.relative_to(check_pages.ROOT)): check_pages.missing_targets(page)
        for page in check_pages.pages()
        if check_pages.missing_targets(page)
    }
    assert broken == {}


def test_the_gallery_links_to_all_ten_narratives():
    text = (check_pages.ROOT / "index.html").read_text(encoding="utf-8")
    targets = [
        ref
        for ref in check_pages.local_references(text)
        if ref[:2].isdigit()
    ]
    assert len(targets) == 10
    assert len({target.split("/")[0] for target in targets}) == 10


def test_every_narrative_is_reachable_from_the_gallery():
    gallery = check_pages.ROOT / "index.html"
    text = gallery.read_text(encoding="utf-8")
    refs = [ref for ref in check_pages.local_references(text) if ref[:2].isdigit()]

    for page in check_pages.pages()[1:]:
        folder = page.parent.name
        assert any(ref.startswith(folder) and check_pages.resolve(gallery, ref).exists() for ref in refs), folder


def test_remote_links_are_skipped():
    text = '<a href="https://example.com">x</a><img src="assets/favicon.svg">'
    assert check_pages.local_references(text) == ["assets/favicon.svg"]
