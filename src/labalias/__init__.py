"""labalias: map lab test names as printed on reports to LOINC codes and one unit.

Not a medical device. Gives no clinical advice and no reference ranges.
"""

from __future__ import annotations

from ._data import AMBIGUOUS, MARKERS, SOURCES, Ambiguous, Conversion, Marker
from .core import Result, get_marker, list_markers, normalize, normalize_name
from .units import normalize_unit

__version__ = "0.1.0"

# Copied verbatim from https://loinc.org/license/, accessed 2026-12-07.
LOINC_NOTICE = (
    "This material contains content from LOINC (http://loinc.org). LOINC is copyright "
    "© Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and "
    "Codes (LOINC) Committee and is available at no cost under the license at "
    "http://loinc.org/license. LOINC® is a registered United States trademark of "
    "Regenstrief Institute, Inc."
)

__all__ = [
    "AMBIGUOUS",
    "LOINC_NOTICE",
    "MARKERS",
    "SOURCES",
    "Ambiguous",
    "Conversion",
    "Marker",
    "Result",
    "__version__",
    "get_marker",
    "list_markers",
    "normalize",
    "normalize_name",
    "normalize_unit",
]
