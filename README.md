# labalias

Give it a lab test name and unit the way a report printed them, and get back a
LOINC code and the value in one consistent unit. If the name is ambiguous, or
the unit is not one it knows, it says `needs_review=True` instead of guessing.

It is aimed at the names printed on Indian and South Asian lab reports, such as
`S. Creatinine`, `Glyco Hb`, `SGPT`, `SGOT`, `TLC`, `PCV` and
platelet counts in `lakhs/cumm`.

> **Not a medical device. Not clinical advice.** labalias maps names and converts
> numbers. It does not interpret results, flag abnormal values or give reference
> ranges. Check its output before you rely on it.

Status: v0.1.0, early. 25 markers. Pure Python, no dependencies, no network
calls. Not yet published on PyPI.

## Install

From a local checkout:

```bash
pip install .
```

Python 3.10 or newer.

## Use

```python
from labalias import normalize

r = normalize("S. Creatinine", 88.4, "µmol/L")
r.loinc_code               # '2160-0'
r.loinc_long_common_name   # 'Creatinine [Mass/volume] in Serum or Plasma'
r.value, r.canonical_unit  # (0.99998..., 'mg/dL')
r.needs_review             # False
r.conversion_source        # the PubChem record the factor comes from

normalize("Platelet count", 2.5, "lakhs/cumm").value   # 250.0 (10^3/uL)
normalize("Glyco Hb", 48, "mmol/mol").value            # 6.54304 (%), NGSP equation

normalize("TC").needs_review      # True: total count or total cholesterol?
normalize("TC").candidates        # ('26464-8', '2093-3')
normalize("DLC").needs_review     # True: a panel, not one value
normalize("SGPT", 30, "IU/L").needs_review  # True: IU/L vs U/L is not verified yet
```

Command line (prints JSON; exit code 1 when review is needed):

```bash
labalias "S. Creatinine" 1.1 mg/dL
labalias --list
labalias --notice
```

## What you get back

`normalize(name, value=None, unit=None)` returns a frozen `Result`:

| Field | Meaning |
|---|---|
| `matched` | A single marker was found for the name. |
| `loinc_code`, `loinc_long_common_name` | The LOINC code and its long common name, or `None`. |
| `canonical_unit` | The one unit labalias reports this marker in. |
| `value` | The value converted to `canonical_unit`, or `None` if it could not be converted. |
| `confidence` | `"high"`, `"medium"` (mapping rests on an assumption stated in `notes`), or `"none"`. |
| `needs_review` | `True` if the name is unknown or ambiguous, the unit is unknown, or the value is not a plain number. |
| `notes` | Plain-language reasons. |
| `candidates` | For ambiguous names, the codes in the table it might be. |
| `conversion_source` | The public source of the factor used, if any. |

## Rules it follows

- Matching ignores case and punctuation. A leading `S.` or `Serum` is dropped
  only if the rest is a known name.
- Matching is exact against a curated alias list. There is no fuzzy matching, so
  it cannot return a wrong code with high confidence because two names look alike.
- A name that fits more than one marker returns no code and `needs_review=True`.
- An unknown unit returns `needs_review=True` and no value. A value is never
  passed through as if its unit were known.
- Every LOINC code was checked on loinc.org, and every conversion factor has a
  public source. Both are listed in [docs/SOURCES.md](docs/SOURCES.md).
  Anything that could not be verified is left out and listed in
  [docs/UNVERIFIED.md](docs/UNVERIFIED.md).

## Markers in v0.1

`*` = some names map under a stated assumption (`confidence="medium"`), for
example `PCV` (method not printed) or `Fasting blood sugar` (specimen printed
as "blood"). Run `labalias --list` for every alias.

| LOINC | Long common name | Unit | Some names it accepts |
|---|---|---|---|
| 718-7 | Hemoglobin [Mass/volume] in Blood | g/dL | hemoglobin, haemoglobin, hb, hgb |
| 4544-3 | Hematocrit [Volume Fraction] of Blood by Automated count | % | pcv, packed cell volume * |
| 26464-8 | Leukocytes [#/volume] in Blood | 10^3/uL | tlc, total leucocyte count, total leukocyte count, total wbc count |
| 26515-7 | Platelets [#/volume] in Blood | 10^3/uL | platelet count, platelets, plt, total platelet count |
| 26453-1 | Erythrocytes [#/volume] in Blood | 10^6/uL | rbc count, rbc, total rbc count, red blood cell count |
| 1558-6 | Fasting glucose [Mass/volume] in Serum or Plasma | mg/dL | fasting glucose, fasting plasma glucose, glucose fasting, plasma glucose fasting, fasting blood sugar, fbs * |
| 2345-7 | Glucose [Mass/volume] in Serum or Plasma | mg/dL | glucose, plasma glucose, glucose random, random glucose, random blood sugar, rbs * |
| 4548-4 | Hemoglobin A1c/Hemoglobin.total in Blood | % | hba1c, hb a1c, a1c, glycosylated hb |
| 2093-3 | Cholesterol [Mass/volume] in Serum or Plasma | mg/dL | total cholesterol, cholesterol, cholesterol total, chol |
| 2085-9 | Cholesterol in HDL [Mass/volume] in Serum or Plasma | mg/dL | hdl, hdl cholesterol, hdl c, cholesterol hdl |
| 2089-1 | Cholesterol in LDL [Mass/volume] in Serum or Plasma | mg/dL | ldl, ldl cholesterol, ldl c, cholesterol ldl |
| 2571-8 | Triglyceride [Mass/volume] in Serum or Plasma | mg/dL | triglycerides, triglyceride, tg, tgl |
| 2160-0 | Creatinine [Mass/volume] in Serum or Plasma | mg/dL | creatinine, creat, creatinine serum, creatinine s |
| 3091-6 | Urea [Mass/volume] in Serum or Plasma | mg/dL | urea, urea serum, urea s, blood urea * |
| 3094-0 | Urea nitrogen [Mass/volume] in Serum or Plasma | mg/dL | bun, blood urea nitrogen, urea nitrogen, bun blood urea nitrogen |
| 1742-6 | Alanine aminotransferase [Enzymatic activity/volume] in Serum or Plasma | U/L | alt, sgpt, alt sgpt, sgpt alt |
| 1920-8 | Aspartate aminotransferase [Enzymatic activity/volume] in Serum or Plasma | U/L | ast, sgot, ast sgot, sgot ast |
| 6768-6 | Alkaline phosphatase [Enzymatic activity/volume] in Serum or Plasma | U/L | alkaline phosphatase, alp, alk phos, alk phosphatase |
| 1975-2 | Bilirubin.total [Mass/volume] in Serum or Plasma | mg/dL | total bilirubin, bilirubin total, t bilirubin, tbil |
| 3016-3 | Thyrotropin [Units/volume] in Serum or Plasma | mIU/L | tsh, thyroid stimulating hormone, thyrotropin, tsh thyroid stimulating hormone |
| 3024-7 | Thyroxine (T4) free [Mass/volume] in Serum or Plasma | ng/dL | free t4, ft4, free thyroxine, thyroxine free |
| 3026-2 | Thyroxine (T4) [Mass/volume] in Serum or Plasma | ug/dL | t4, total t4, thyroxine, total thyroxine |
| 3053-6 | Triiodothyronine (T3) [Mass/volume] in Serum or Plasma | ng/dL | t3, total t3, triiodothyronine, total triiodothyronine |
| 62292-8 | 25-Hydroxyvitamin D3+25-Hydroxyvitamin D2 [Mass/volume] in Serum or Plasma | ng/mL | 25 oh vitamin d, 25 hydroxy vitamin d, 25 hydroxyvitamin d, vitamin d 25 oh |
| 2132-9 | Cobalamin (Vitamin B12) [Mass/volume] in Serum or Plasma | pg/mL | vitamin b12, vit b12, b12, cobalamin |

Not in v0.1 (returns `needs_review`): triglycerides, vitamin D and B12 in SI
units, `IU/L` for enzymes, `gm%`, and the markers listed in
[docs/UNVERIFIED.md](docs/UNVERIFIED.md).

## Prior art, and how this differs

Other open projects cover parts of this job. Each link below was checked on
7 December 2026.

- [longitude-loinc-normalize](https://github.com/dorje75/longitude-loinc-normalize)
  (TypeScript, MIT): maps printed lab test names to LOINC and converts results to
  one unit, with a needs-review flag. It covers a small set of tests and, per its
  README, is not on npm yet. labalias is a Python take on the same problem, with
  more aliases from Indian reports and explicit handling of names that are
  ambiguous on those reports (`TC`, `DLC`, "Vitamin D").
- [labunits](https://pypi.org/project/labunits/) (Python): converts analyte
  values between traditional and SI units, keyed by LOINC code. It starts from a
  LOINC code; labalias starts from the printed name.
- [lifefrom-units](https://pypi.org/project/lifefrom-units/) (Python and
  TypeScript): normalises lab unit spellings and converts values with sourced,
  analyte-specific factors. Its focus is units; labalias's focus is the test name.
- [loinc_unit_harmonization](https://github.com/PrecisionHealthIntelligence/loinc_unit_harmonization)
  (Python notebook): processes FHIR Observation bundles to correct LOINC codes
  and units, written to accompany a JMIR Medical Informatics paper. It works on
  data that already carries LOINC codes, not on printed names.

If you need unit conversion for data that already has LOINC codes, those
libraries may suit you better.

## Contributing

Small, sourced additions are welcome: one alias group, one marker, one test.
See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md). Ideas for first issues are in
[docs/STARTER_ISSUES.md](docs/STARTER_ISSUES.md).

## LOINC notice

This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.

labalias includes 25 LOINC codes, each with its LOINC long common name. It does
not include the LOINC table. The notice above is copied from
https://loinc.org/license/ and is also in [LOINC_NOTICE.txt](LOINC_NOTICE.txt).

## Licence

The labalias code is MIT licensed. See [LICENSE](LICENSE). Copyright (c) 2026
Aditya Singh. The MIT licence does not cover LOINC content, which is under the
LOINC licence above.
