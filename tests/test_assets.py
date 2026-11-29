import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_pages

ASSETS = check_pages.ROOT / "assets"


def test_the_asset_folder_is_there():
    assert ASSETS.is_dir()
    assert (ASSETS / "favicon.svg").is_file()
    assert (ASSETS / "logo-dark.svg").is_file()


def test_assets_are_not_empty():
    for asset in ASSETS.iterdir():
        assert asset.stat().st_size > 100, asset


def test_every_page_links_a_resolvable_favicon():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        refs = [ref for ref in check_pages.local_references(text) if "favicon" in ref]
        assert refs, f"{page} has no favicon link"
        for reference in refs:
            assert check_pages.resolve(page, reference).is_file(), (page, reference)


def test_every_asset_reference_resolves():
    for page in check_pages.pages():
        text = page.read_text(encoding="utf-8", errors="replace")
        for reference in check_pages.local_references(text):
            if "assets/" in reference:
                assert check_pages.resolve(page, reference).is_file(), (page, reference)


def test_the_logo_is_available_for_reuse():
    logo = ASSETS / "logo-dark.svg"
    assert logo.read_text(encoding="utf-8").lstrip().startswith("<svg")
