"""Checks on the curated table and its documentation."""

from __future__ import annotations

from pathlib import Path

import labalias
from labalias import AMBIGUOUS, MARKERS, SOURCES

DOCS = Path(__file__).resolve().parent.parent / "docs"


def test_table_size_is_15_to_25() -> None:
    assert 15 <= len(MARKERS) <= 25


def test_codes_are_unique() -> None:
    codes = [m.loinc_code for m in MARKERS]
    assert len(codes) == len(set(codes))


def test_aliases_are_unique_and_normalized() -> None:
    seen: set[str] = set(AMBIGUOUS)
    for m in MARKERS:
        for alias in [*m.aliases, *m.assumed_aliases]:
            assert alias == labalias.normalize_name(alias), alias
            assert alias not in seen, alias
            seen.add(alias)


def test_every_marker_accepts_its_canonical_unit() -> None:
    for m in MARKERS:
        assert labalias.normalize_unit(m.canonical_unit) in m.units, m.loinc_code


def test_every_conversion_has_a_known_source() -> None:
    for m in MARKERS:
        for key, conv in m.units.items():
            if conv.factor != 1.0 or conv.offset != 0.0:
                assert conv.source in SOURCES, (m.loinc_code, key)
            if conv.source is not None:
                assert conv.source in SOURCES, (m.loinc_code, key)


def test_every_code_and_source_is_listed_in_sources_md() -> None:
    text = (DOCS / "SOURCES.md").read_text(encoding="utf-8")
    for m in MARKERS:
        assert f"https://loinc.org/{m.loinc_code}/" in text, m.loinc_code
        assert m.long_common_name in text, m.loinc_code
    for url in SOURCES.values():
        assert url.rsplit(" ", 1)[-1] in text, url


def test_loinc_notice_is_verbatim() -> None:
    expected = (
        "This material contains content from LOINC (http://loinc.org). LOINC is copyright "
        "© Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and "
        "Codes (LOINC) Committee and is available at no cost under the license at "
        "http://loinc.org/license. LOINC® is a registered United States trademark of "
        "Regenstrief Institute, Inc."
    )
    assert labalias.LOINC_NOTICE == expected
    root = DOCS.parent
    assert expected in (root / "LOINC_NOTICE.txt").read_text(encoding="utf-8")
    assert expected in (root / "README.md").read_text(encoding="utf-8")
