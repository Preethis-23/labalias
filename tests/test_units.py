"""Unit handling. All values are made up."""

from __future__ import annotations

import pytest

from labalias import normalize, normalize_unit


@pytest.mark.parametrize(
    ("raw", "key"),
    [
        ("mg/dL", "mg/dl"),
        ("MG/DL", "mg/dl"),
        ("gm/dl", "g/dl"),
        ("µmol/L", "umol/l"),
        ("μmol/L", "umol/l"),  # Greek mu
        ("mcg/dL", "ug/dl"),
        ("x10^3/µL", "10^3/ul"),
        ("10³/µL", "10^3/ul"),
        ("10*3/uL", "10^3/ul"),
        ("× 10⁹/L", "10^9/l"),
        ("cells/cumm", "/mm3"),
        ("/cu.mm", "/mm3"),
        ("Lakhs/cumm", "lakh/mm3"),
        ("million/cumm", "million/mm3"),
        ("µIU/mL", "uiu/ml"),
        ("microIU/mL", "uiu/ml"),
        (" mIU/L ", "miu/l"),
    ],
)
def test_unit_spellings(raw: str, key: str) -> None:
    assert normalize_unit(raw) == key


def test_mil_is_not_read_as_million() -> None:
    # In Spanish "mil" is a thousand, so it must not be rewritten.
    assert normalize_unit("mil/mm3") == "mil/mm3"
    assert normalize("RBC count", 4.5, "mil/mm3").needs_review is True


@pytest.mark.parametrize(
    ("name", "value", "unit", "expected", "canonical"),
    [
        ("Haemoglobin", 13.5, "g/dL", 13.5, "g/dL"),
        ("Haemoglobin", 135, "g/L", 13.5, "g/dL"),
        ("TLC", 7000, "cells/cumm", 7.0, "10^3/uL"),
        ("TLC", 7.0, "10^9/L", 7.0, "10^3/uL"),
        ("Platelet count", 2.5, "lakhs/cumm", 250.0, "10^3/uL"),
        ("Platelet count", 250000, "/uL", 250.0, "10^3/uL"),
        ("RBC count", 4.5, "million/cumm", 4.5, "10^6/uL"),
        ("RBC count", 4.5, "x10^12/L", 4.5, "10^6/uL"),
        ("Fasting Glucose", 5.0, "mmol/L", 90.08, "mg/dL"),
        ("Glyco Hb", 48, "mmol/mol", 6.54304, "%"),
        ("Total Cholesterol", 5.0, "mmol/L", 193.35, "mg/dL"),
        ("HDL Cholesterol", 1.0, "mmol/L", 38.67, "mg/dL"),
        ("S. Creatinine", 88.4, "µmol/L", 0.99998, "mg/dL"),
        ("Urea", 5.0, "mmol/L", 30.028, "mg/dL"),
        ("Total Bilirubin", 17.1, "umol/L", 0.999837, "mg/dL"),
        ("TSH", 2.0, "µIU/mL", 2.0, "mIU/L"),
        ("Free T4", 15, "pmol/L", 1.165305, "ng/dL"),
        ("T4", 100, "nmol/L", 7.7687, "ug/dL"),
        ("T3", 1.5, "nmol/L", 97.6455, "ng/dL"),
        ("T3", 1.2, "ng/mL", 120.0, "ng/dL"),
        ("Vitamin B12", 400, "ng/L", 400.0, "pg/mL"),
    ],
)
def test_conversions(name, value, unit, expected, canonical) -> None:
    r = normalize(name, value, unit)
    assert r.needs_review is False, r.notes
    assert r.canonical_unit == canonical
    assert r.value == pytest.approx(expected, rel=1e-6)


def test_conversion_reports_its_source() -> None:
    assert "ngsp.org" in normalize("HbA1c", 48, "mmol/mol").conversion_source
    assert "pubchem" in normalize("Glucose", 5, "mmol/L").conversion_source
    assert normalize("Glucose", 90, "mg/dL").conversion_source is None


@pytest.mark.parametrize(
    ("name", "unit"),
    [
        ("SGPT", "IU/L"),  # IU/L vs U/L is unverified, see docs/UNVERIFIED.md
        ("Triglycerides", "mmol/L"),  # no cited factor yet
        ("25-OH Vitamin D", "nmol/L"),  # no cited factor yet
        ("Vitamin B12", "pmol/L"),  # no cited factor yet
        ("BUN", "mmol/L"),  # no cited factor yet
        ("Haemoglobin", "gm%"),  # unverified spelling
        ("Glucose", "bananas"),
    ],
)
def test_unknown_unit_needs_review_and_value_is_not_passed_through(name, unit) -> None:
    r = normalize(name, 1.0, unit)
    assert r.loinc_code is not None
    assert r.needs_review is True
    assert r.value is None


def test_value_without_unit_needs_review() -> None:
    r = normalize("Glucose", 90)
    assert r.needs_review is True
    assert r.value is None


@pytest.mark.parametrize("value", ["<5", "5,4", "high", "nan", True, [1]])
def test_value_that_is_not_a_plain_number_needs_review(value) -> None:
    r = normalize("Glucose", value, "mg/dL")
    assert r.needs_review is True
    assert r.value is None


def test_numeric_string_is_accepted() -> None:
    assert normalize("Glucose", " 92 ", "mg/dL").value == 92.0


def test_name_only_does_not_need_review() -> None:
    r = normalize("SGOT")
    assert r.needs_review is False
    assert r.value is None


def test_unit_only_is_checked() -> None:
    assert normalize("SGOT", unit="U/L").needs_review is False
    assert normalize("SGOT", unit="mg/dL").needs_review is True
