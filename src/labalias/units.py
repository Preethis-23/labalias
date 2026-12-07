"""Unit-string cleanup.

This only rewrites *spellings* of the same unit (case, micro sign, "gm" for "g",
"cumm" for "mm3", superscripts). It never changes a scale. Scale changes live in
the marker table, each with a cited source.
"""

from __future__ import annotations

import re

_SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")

# Applied in order, after lower-casing and removing spaces.
_REWRITES: tuple[tuple[str, str], ...] = (
    (r"[µμ]", "u"),  # micro sign (U+00B5) and Greek mu (U+03BC)
    (r"mcg", "ug"),
    (r"micro(?=iu|g|mol)", "u"),
    (r"\*\*", "^"),
    (r"×", "x"),
    (r"10\*(?=\d)", "10^"),
    (r"^x(?=10\^)", ""),  # "x10^3/uL" -> "10^3/uL"
    (r"^cells?(?=/)", ""),  # "cells/cumm" -> "/cumm"
    # Only the full word: "mil" means thousand in Spanish, so it is not rewritten.
    (r"^millions?(?=/)", "million"),
    (r"^lakhs?(?=/)", "lakh"),
    (r"(?<=/)(?:cumm|cu\.mm|mm\^3|mm3)$", "mm3"),
    (r"^gms?(?=/)", "g"),
    (r"\.$", ""),
)


def normalize_unit(unit: str) -> str:
    """Return a lower-case, space-free spelling of ``unit`` used as a table key.

    >>> normalize_unit(" x10³/µL ")
    '10^3/ul'
    >>> normalize_unit("Lakhs/cumm")
    'lakh/mm3'
    """
    s = unit.strip().lower()
    s = re.sub(r"10([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "10^" + m.group(1).translate(_SUPERSCRIPT), s)
    s = re.sub(r"\s+", "", s)
    for pattern, repl in _REWRITES:
        s = re.sub(pattern, repl, s)
    return s
