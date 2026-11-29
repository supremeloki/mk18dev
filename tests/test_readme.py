import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_pages

README = (check_pages.ROOT / "README.md").read_text(encoding="utf-8")


def test_the_readme_lists_all_ten_narratives():
    for number in range(1, 11):
        assert f"| {number:02d} |" in README, number


def test_the_readme_table_has_ten_rows():
    rows = [
        line
        for line in README.splitlines()
        if line.startswith("| ") and line.split("|")[1].strip().isdigit()
    ]
    assert len(rows) == 10


def test_the_readme_explains_the_data_source():
    assert "داده" in README or "data" in README.lower()


def test_the_readme_has_sections():
    headings = [line for line in README.splitlines() if line.startswith("## ")]
    assert len(headings) >= 3


def test_the_readme_is_long_enough_to_be_useful():
    assert len(README) > 1500
