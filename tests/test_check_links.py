import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_links  # noqa: E402

REPO = Path(__file__).resolve().parents[1]


def write(tmp, name, text):
    p = tmp / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def test_repository_has_no_broken_links():
    n, errors = check_links.check(REPO)
    assert n >= 15
    assert errors == []


def test_missing_file_and_missing_anchor_fail(tmp_path):
    write(tmp_path, "a.md", "# A\n\n[ok](b.md#rule-1-x) [gone](c.md) [bad](b.md#nope) [self](#a)\n")
    write(tmp_path, "b.md", "# B\n\n## Rule 1: x\n")
    _, errors = check_links.check(tmp_path)
    assert len(errors) == 2
    assert any("c.md: no such file" in e for e in errors)
    assert any("#nope" in e for e in errors)


def test_links_in_code_and_external_links_are_ignored(tmp_path):
    write(tmp_path, "a.md", "# A\n\n```\n[x](missing.md)\n```\n\n`[y](missing.md)` [web](https://example.org/x)\n")
    _, errors = check_links.check(tmp_path)
    assert errors == []


def test_numbered_heading_slug_matches_the_links_we_use():
    assert check_links.slug("12. Tool failures do not block the system's fixes") == \
        "12-tool-failures-do-not-block-the-systems-fixes"
    assert check_links.slug("20. Stand-ins must have the real tool's limits") == \
        "20-stand-ins-must-have-the-real-tools-limits"


def test_duplicate_headings_get_numbered_anchors(tmp_path):
    write(tmp_path, "a.md", "# A\n\n## Apply\n\n## Apply\n\n[second](#apply-1)\n")
    _, errors = check_links.check(tmp_path)
    assert errors == []
