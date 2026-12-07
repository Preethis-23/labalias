"""Curated marker table.

Every LOINC code below was looked up on loinc.org and cross-checked against the
NLM Clinical Tables LOINC API. Every conversion cites a key in ``SOURCES``.
Both are listed with URLs in ``docs/SOURCES.md``. Anything that could not be
verified is left out and listed in ``docs/UNVERIFIED.md``.

Unit keys are the *normalized* spellings produced by ``labalias.units.normalize_unit``.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType

# Public sources for every conversion factor. Keys are referenced by Conversion.source.
SOURCES: Mapping[str, str] = MappingProxyType(
    {
        "si-prefix": "NIST, Metric (SI) Prefixes: https://www.nist.gov/pml/owm/metric-si-prefixes",
        "si-litre": (
            "NIST SP 811, Chapter 5, Table 6 (1 L = 1 dm3 = 10^-3 m3, so 1 mm3 = 1 uL): "
            "https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si"
        ),
        "lakh": (
            "Oxford Learner's Dictionaries, 'lakh' (Indian English): a hundred thousand: "
            "https://www.oxfordlearnersdictionaries.com/definition/english/lakh"
        ),
        "ngsp-master-equation": (
            "NGSP, IFCC Standardization of HbA1c: NGSP = [0.09148 * IFCC] + 2.152 "
            "(IFCC in mmol/mol): https://ngsp.org/ifccngsp.asp"
        ),
        "pubchem-5793": "PubChem CID 5793 (D-Glucose), molecular weight 180.16 g/mol: "
        "https://pubchem.ncbi.nlm.nih.gov/compound/5793",
        "pubchem-5997": "PubChem CID 5997 (Cholesterol), molecular weight 386.7 g/mol: "
        "https://pubchem.ncbi.nlm.nih.gov/compound/5997",
        "pubchem-588": "PubChem CID 588 (Creatinine), molecular weight 113.12 g/mol: "
        "https://pubchem.ncbi.nlm.nih.gov/compound/588",
        "pubchem-1176": "PubChem CID 1176 (Urea), molecular weight 60.056 g/mol: "
        "https://pubchem.ncbi.nlm.nih.gov/compound/1176",
        "pubchem-5280352": "PubChem CID 5280352 (Bilirubin), molecular weight 584.7 g/mol: "
        "https://pubchem.ncbi.nlm.nih.gov/compound/5280352",
        "pubchem-5819": "PubChem CID 5819 (Thyroxine), molecular weight 776.87 g/mol: "
        "https://pubchem.ncbi.nlm.nih.gov/compound/5819",
        "pubchem-5920": "PubChem CID 5920 (Liothyronine, T3), molecular weight 650.97 g/mol: "
        "https://pubchem.ncbi.nlm.nih.gov/compound/5920",
    }
)

# Molar masses (g/mol) from the PubChem records above.
_MOLAR_MASS = {
    "glucose": 180.16,
    "cholesterol": 386.7,
    "creatinine": 113.12,
    "urea": 60.056,
    "bilirubin": 584.7,
    "thyroxine": 776.87,
    "triiodothyronine": 650.97,
}


@dataclass(frozen=True)
class Conversion:
    """canonical_value = value * factor + offset."""

    factor: float
    offset: float = 0.0
    source: str | None = None  # key into SOURCES; None means "same unit, different spelling"


IDENTITY = Conversion(1.0)


def _milli_molar_to_mg_dl(molar_mass: float, source: str) -> Conversion:
    # 1 mmol/L = M mg/L = M/10 mg/dL
    return Conversion(molar_mass / 10, source=source)


def _micro_molar_to_mg_dl(molar_mass: float, source: str) -> Conversion:
    # 1 umol/L = M ug/L = M/10000 mg/dL
    return Conversion(molar_mass / 10_000, source=source)


@dataclass(frozen=True)
class Marker:
    loinc_code: str
    long_common_name: str  # LOINC LONG_COMMON_NAME, copied from loinc.org
    canonical_unit: str
    aliases: tuple[str, ...]  # normalized names that map with high confidence
    units: Mapping[str, Conversion]
    # normalized names that map only under a stated assumption (confidence "medium")
    assumed_aliases: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Ambiguous:
    reason: str
    candidates: tuple[str, ...] = ()  # LOINC codes from this table it might be


# Shared unit maps -----------------------------------------------------------

_COUNT_PER_NANOLITRE = {  # canonical 10^3/uL
    "10^3/ul": IDENTITY,
    "10^9/l": Conversion(1.0, source="si-prefix"),  # 10^9 per 10^6 uL = 10^3/uL
    "/ul": Conversion(0.001, source="si-prefix"),
    "/mm3": Conversion(0.001, source="si-litre"),  # 1 mm3 = 1 uL
}

_COUNT_MILLION = {  # canonical 10^6/uL
    "10^6/ul": IDENTITY,
    "10^12/l": Conversion(1.0, source="si-prefix"),  # 10^12 per 10^6 uL = 10^6/uL
    "million/ul": Conversion(1.0, source="si-prefix"),  # mega = 10^6 = million
    "million/mm3": Conversion(1.0, source="si-litre"),
}


def _cholesterol_units() -> dict[str, Conversion]:
    return {
        "mg/dl": IDENTITY,
        "mmol/l": _milli_molar_to_mg_dl(_MOLAR_MASS["cholesterol"], "pubchem-5997"),
    }


_TSH_UNITS = {  # canonical mIU/L
    "miu/l": IDENTITY,
    "uiu/ml": Conversion(1.0, source="si-prefix"),  # 10^-6 IU / 10^-3 L = 10^-3 IU/L
}

_ENZYME_UNITS = {"u/l": IDENTITY}


MARKERS: tuple[Marker, ...] = (
    # --- Complete blood count -------------------------------------------------
    Marker(
        "718-7",
        "Hemoglobin [Mass/volume] in Blood",
        "g/dL",
        (
            "hemoglobin",
            "haemoglobin",
            "hb",
            "hgb",
            "hemoglobin hb",
            "haemoglobin hb",
            "hb haemoglobin",
            "hb hemoglobin",
        ),
        {"g/dl": IDENTITY, "g/l": Conversion(0.1, source="si-prefix")},
    ),
    Marker(
        "4544-3",
        "Hematocrit [Volume Fraction] of Blood by Automated count",
        "%",
        (),
        {"%": IDENTITY},
        assumed_aliases={
            a: (
                "Method not printed. Mapped to the automated-count hematocrit term 4544-3; "
                "a centrifuged (spun) PCV is LOINC 4545-0."
            )
            for a in (
                "pcv",
                "packed cell volume",
                "hematocrit",
                "haematocrit",
                "hct",
                "pcv hct",
                "hct pcv",
                "hematocrit hct",
                "haematocrit pcv",
            )
        },
    ),
    Marker(
        "26464-8",
        "Leukocytes [#/volume] in Blood",
        "10^3/uL",
        (
            "tlc",
            "total leucocyte count",
            "total leukocyte count",
            "total wbc count",
            "wbc count",
            "wbc",
            "white blood cell count",
            "white blood cells",
            "white cell count",
            "leucocyte count",
            "leukocyte count",
            "leucocytes",
            "leukocytes",
            "tlc wbc",
            "wbc tlc",
            "total leucocyte count tlc",
            "total leukocyte count tlc",
        ),
        _COUNT_PER_NANOLITRE,
    ),
    Marker(
        "26515-7",
        "Platelets [#/volume] in Blood",
        "10^3/uL",
        (
            "platelet count",
            "platelets",
            "plt",
            "total platelet count",
            "platelet count plt",
            "plt count",
        ),
        {
            **_COUNT_PER_NANOLITRE,
            "lakh/ul": Conversion(100.0, source="lakh"),  # 1 lakh = 10^5 = 100 x 10^3
            "lakh/mm3": Conversion(100.0, source="lakh"),
        },
    ),
    Marker(
        "26453-1",
        "Erythrocytes [#/volume] in Blood",
        "10^6/uL",
        (
            "rbc count",
            "rbc",
            "total rbc count",
            "red blood cell count",
            "red cell count",
            "erythrocyte count",
            "erythrocytes",
            "red blood cells",
        ),
        _COUNT_MILLION,
    ),
    # --- Glucose / HbA1c ------------------------------------------------------
    Marker(
        "1558-6",
        "Fasting glucose [Mass/volume] in Serum or Plasma",
        "mg/dL",
        (
            "fasting glucose",
            "fasting plasma glucose",
            "glucose fasting",
            "plasma glucose fasting",
            "fpg",
            "fasting serum glucose",
            "glucose fasting plasma",
        ),
        {
            "mg/dl": IDENTITY,
            "mmol/l": _milli_molar_to_mg_dl(_MOLAR_MASS["glucose"], "pubchem-5793"),
        },
        assumed_aliases={
            a: (
                "Report says 'blood'. Mapped to the serum/plasma term 1558-6; "
                "check the specimen if whole-blood glucose matters."
            )
            for a in (
                "fasting blood sugar",
                "fbs",
                "blood sugar fasting",
                "fasting blood glucose",
                "blood glucose fasting",
                "bsf",
            )
        },
    ),
    Marker(
        "2345-7",
        "Glucose [Mass/volume] in Serum or Plasma",
        "mg/dL",
        (
            "glucose",
            "plasma glucose",
            "glucose random",
            "random glucose",
            "random plasma glucose",
            "plasma glucose random",
        ),
        {
            "mg/dl": IDENTITY,
            "mmol/l": _milli_molar_to_mg_dl(_MOLAR_MASS["glucose"], "pubchem-5793"),
        },
        assumed_aliases={
            a: (
                "Report says 'blood'. Mapped to the serum/plasma term 2345-7; "
                "check the specimen if whole-blood glucose matters."
            )
            for a in (
                "random blood sugar",
                "rbs",
                "blood sugar random",
                "blood sugar",
                "blood glucose",
                "random blood glucose",
            )
        },
    ),
    Marker(
        "4548-4",
        "Hemoglobin A1c/Hemoglobin.total in Blood",
        "%",
        (
            "hba1c",
            "hb a1c",
            "a1c",
            "glycosylated hb",
            "glycosylated hemoglobin",
            "glycosylated haemoglobin",
            "glyco hb",
            "glycated hb",
            "glycated hemoglobin",
            "glycated haemoglobin",
            "hemoglobin a1c",
            "haemoglobin a1c",
            "hba1c glycosylated hb",
            "glycosylated hb hba1c",
            "glycosylated hemoglobin hba1c",
            "hba1c glycated hemoglobin",
        ),
        {
            "%": IDENTITY,
            "mmol/mol": Conversion(0.09148, 2.152, source="ngsp-master-equation"),
        },
    ),
    # --- Lipids ---------------------------------------------------------------
    Marker(
        "2093-3",
        "Cholesterol [Mass/volume] in Serum or Plasma",
        "mg/dL",
        (
            "total cholesterol",
            "cholesterol",
            "cholesterol total",
            "chol",
            "t cholesterol",
            "total chol",
        ),
        _cholesterol_units(),
    ),
    Marker(
        "2085-9",
        "Cholesterol in HDL [Mass/volume] in Serum or Plasma",
        "mg/dL",
        (
            "hdl",
            "hdl cholesterol",
            "hdl c",
            "cholesterol hdl",
            "hdl chol",
            "high density lipoprotein cholesterol",
            "hdl cholesterol hdl c",
        ),
        _cholesterol_units(),
    ),
    Marker(
        "2089-1",
        "Cholesterol in LDL [Mass/volume] in Serum or Plasma",
        "mg/dL",
        (
            "ldl",
            "ldl cholesterol",
            "ldl c",
            "cholesterol ldl",
            "ldl chol",
            "low density lipoprotein cholesterol",
            "ldl cholesterol ldl c",
        ),
        _cholesterol_units(),
    ),
    Marker(
        "2571-8",
        "Triglyceride [Mass/volume] in Serum or Plasma",
        "mg/dL",
        ("triglycerides", "triglyceride", "tg", "tgl", "triglycerides tg"),
        # mmol/L is deliberately absent: see docs/UNVERIFIED.md
        {"mg/dl": IDENTITY},
    ),
    # --- Kidney ---------------------------------------------------------------
    Marker(
        "2160-0",
        "Creatinine [Mass/volume] in Serum or Plasma",
        "mg/dL",
        ("creatinine", "creat", "creatinine serum", "creatinine s"),
        {
            "mg/dl": IDENTITY,
            "umol/l": _micro_molar_to_mg_dl(_MOLAR_MASS["creatinine"], "pubchem-588"),
            "mmol/l": _milli_molar_to_mg_dl(_MOLAR_MASS["creatinine"], "pubchem-588"),
        },
    ),
    Marker(
        "3091-6",
        "Urea [Mass/volume] in Serum or Plasma",
        "mg/dL",
        ("urea", "urea serum", "urea s"),
        {
            "mg/dl": IDENTITY,
            "mmol/l": _milli_molar_to_mg_dl(_MOLAR_MASS["urea"], "pubchem-1176"),
        },
        assumed_aliases={
            "blood urea": (
                "Printed as 'blood urea'. Mapped to the serum/plasma urea term 3091-6. "
                "This is urea, not urea nitrogen (BUN, 3094-0)."
            ),
        },
    ),
    Marker(
        "3094-0",
        "Urea nitrogen [Mass/volume] in Serum or Plasma",
        "mg/dL",
        (
            "bun",
            "blood urea nitrogen",
            "urea nitrogen",
            "bun blood urea nitrogen",
            "blood urea nitrogen bun",
        ),
        # mmol/L is deliberately absent: see docs/UNVERIFIED.md
        {"mg/dl": IDENTITY},
    ),
    # --- Liver ----------------------------------------------------------------
    Marker(
        "1742-6",
        "Alanine aminotransferase [Enzymatic activity/volume] in Serum or Plasma",
        "U/L",
        (
            "alt",
            "sgpt",
            "alt sgpt",
            "sgpt alt",
            "alanine aminotransferase",
            "alanine transaminase",
            "alat",
        ),
        _ENZYME_UNITS,
    ),
    Marker(
        "1920-8",
        "Aspartate aminotransferase [Enzymatic activity/volume] in Serum or Plasma",
        "U/L",
        (
            "ast",
            "sgot",
            "ast sgot",
            "sgot ast",
            "aspartate aminotransferase",
            "aspartate transaminase",
            "asat",
        ),
        _ENZYME_UNITS,
    ),
    Marker(
        "6768-6",
        "Alkaline phosphatase [Enzymatic activity/volume] in Serum or Plasma",
        "U/L",
        ("alkaline phosphatase", "alp", "alk phos", "alk phosphatase", "alkaline phosphatase alp"),
        _ENZYME_UNITS,
    ),
    Marker(
        "1975-2",
        "Bilirubin.total [Mass/volume] in Serum or Plasma",
        "mg/dL",
        (
            "total bilirubin",
            "bilirubin total",
            "t bilirubin",
            "tbil",
            "t bil",
            "bilirubin t",
            "bil total",
            "total bil",
        ),
        {
            "mg/dl": IDENTITY,
            "umol/l": _micro_molar_to_mg_dl(_MOLAR_MASS["bilirubin"], "pubchem-5280352"),
        },
    ),
    # --- Thyroid --------------------------------------------------------------
    Marker(
        "3016-3",
        "Thyrotropin [Units/volume] in Serum or Plasma",
        "mIU/L",
        (
            "tsh",
            "thyroid stimulating hormone",
            "thyrotropin",
            "tsh thyroid stimulating hormone",
            "thyroid stimulating hormone tsh",
        ),
        _TSH_UNITS,
    ),
    Marker(
        "3024-7",
        "Thyroxine (T4) free [Mass/volume] in Serum or Plasma",
        "ng/dL",
        (
            "free t4",
            "ft4",
            "free thyroxine",
            "thyroxine free",
            "t4 free",
            "free thyroxine ft4",
            "ft4 free thyroxine",
        ),
        {
            "ng/dl": IDENTITY,
            # 1 pmol/L = M pg/L = M/10000 ng/dL
            "pmol/l": Conversion(_MOLAR_MASS["thyroxine"] / 10_000, source="pubchem-5819"),
        },
    ),
    Marker(
        "3026-2",
        "Thyroxine (T4) [Mass/volume] in Serum or Plasma",
        "ug/dL",
        (
            "t4",
            "total t4",
            "thyroxine",
            "total thyroxine",
            "t4 total",
            "thyroxine t4",
            "t4 thyroxine",
        ),
        {
            "ug/dl": IDENTITY,
            # 1 nmol/L = M ng/L = M/10000 ug/dL
            "nmol/l": Conversion(_MOLAR_MASS["thyroxine"] / 10_000, source="pubchem-5819"),
        },
    ),
    Marker(
        "3053-6",
        "Triiodothyronine (T3) [Mass/volume] in Serum or Plasma",
        "ng/dL",
        (
            "t3",
            "total t3",
            "triiodothyronine",
            "total triiodothyronine",
            "t3 total",
            "triiodothyronine t3",
            "t3 triiodothyronine",
        ),
        {
            "ng/dl": IDENTITY,
            "ng/ml": Conversion(100.0, source="si-prefix"),
            # 1 nmol/L = M ng/L = M/10 ng/dL
            "nmol/l": Conversion(_MOLAR_MASS["triiodothyronine"] / 10, source="pubchem-5920"),
        },
    ),
    # --- Vitamins -------------------------------------------------------------
    Marker(
        "62292-8",
        "25-Hydroxyvitamin D3+25-Hydroxyvitamin D2 [Mass/volume] in Serum or Plasma",
        "ng/mL",
        (
            "25 oh vitamin d",
            "25 hydroxy vitamin d",
            "25 hydroxyvitamin d",
            "vitamin d 25 oh",
            "vitamin d 25 hydroxy",
            "vitamin d total",
            "total vitamin d",
            "25 oh vit d",
            "vit d 25 oh",
            "vitamin d total 25 hydroxy",
            "25 oh d",
        ),
        # nmol/L is deliberately absent: see docs/UNVERIFIED.md
        {"ng/ml": IDENTITY},
    ),
    Marker(
        "2132-9",
        "Cobalamin (Vitamin B12) [Mass/volume] in Serum or Plasma",
        "pg/mL",
        ("vitamin b12", "vit b12", "b12", "cobalamin", "vitamin b 12", "vit b 12"),
        # pmol/L is deliberately absent: see docs/UNVERIFIED.md
        {"pg/ml": IDENTITY, "ng/l": Conversion(1.0, source="si-prefix")},
    ),
)


# Names that appear on reports but cannot be mapped to one code safely.
AMBIGUOUS: Mapping[str, Ambiguous] = MappingProxyType(
    {
        "tc": Ambiguous(
            "'TC' is used for both total (white cell) count and total cholesterol.",
            ("26464-8", "2093-3"),
        ),
        **{
            name: Ambiguous(
                "DLC (differential leucocyte count) is a panel of several results, "
                "not one value. Map each line of the panel separately."
            )
            for name in (
                "dlc",
                "differential leucocyte count",
                "differential leukocyte count",
                "differential count",
            )
        },
        **{
            name: Ambiguous(
                "'Vitamin D' alone does not say which form was measured "
                "(25-hydroxy total, 25-hydroxy D3 only, or 1,25-dihydroxy).",
                ("62292-8",),
            )
            for name in ("vitamin d", "vit d")
        },
        "bilirubin": Ambiguous(
            "'Bilirubin' alone does not say total, direct or indirect.",
            ("1975-2",),
        ),
    }
)
