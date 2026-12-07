# Sources

Everything in the labalias table comes from a public source listed here. If it
is not listed here, it is not in the table. Things that could not be verified are
in [UNVERIFIED.md](UNVERIFIED.md).

All sources were accessed on **7 December 2026**.

## LOINC codes

Each code was opened on loinc.org (the URL in the last column) and its LOINC long
common name was copied from that page. Each page showed the status **Active** on
the access date. As a second check, each code and long common name was matched
against the NLM Clinical Tables LOINC API, for example
`https://clinicaltables.nlm.nih.gov/api/loinc_items/v3/search?terms=718-7&sf=LOINC_NUM&df=LOINC_NUM,LONG_COMMON_NAME`.
All 25 matched.

The canonical unit column is labalias's own choice (the conventional unit most
often printed on Indian reports). It is not taken from LOINC.

| LOINC | Long common name (from loinc.org) | labalias canonical unit | Source |
|---|---|---|---|
| 718-7 | Hemoglobin [Mass/volume] in Blood | g/dL | https://loinc.org/718-7/ |
| 4544-3 | Hematocrit [Volume Fraction] of Blood by Automated count | % | https://loinc.org/4544-3/ |
| 26464-8 | Leukocytes [#/volume] in Blood | 10^3/uL | https://loinc.org/26464-8/ |
| 26515-7 | Platelets [#/volume] in Blood | 10^3/uL | https://loinc.org/26515-7/ |
| 26453-1 | Erythrocytes [#/volume] in Blood | 10^6/uL | https://loinc.org/26453-1/ |
| 1558-6 | Fasting glucose [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/1558-6/ |
| 2345-7 | Glucose [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/2345-7/ |
| 4548-4 | Hemoglobin A1c/Hemoglobin.total in Blood | % | https://loinc.org/4548-4/ |
| 2093-3 | Cholesterol [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/2093-3/ |
| 2085-9 | Cholesterol in HDL [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/2085-9/ |
| 2089-1 | Cholesterol in LDL [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/2089-1/ |
| 2571-8 | Triglyceride [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/2571-8/ |
| 2160-0 | Creatinine [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/2160-0/ |
| 3091-6 | Urea [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/3091-6/ |
| 3094-0 | Urea nitrogen [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/3094-0/ |
| 1742-6 | Alanine aminotransferase [Enzymatic activity/volume] in Serum or Plasma | U/L | https://loinc.org/1742-6/ |
| 1920-8 | Aspartate aminotransferase [Enzymatic activity/volume] in Serum or Plasma | U/L | https://loinc.org/1920-8/ |
| 6768-6 | Alkaline phosphatase [Enzymatic activity/volume] in Serum or Plasma | U/L | https://loinc.org/6768-6/ |
| 1975-2 | Bilirubin.total [Mass/volume] in Serum or Plasma | mg/dL | https://loinc.org/1975-2/ |
| 3016-3 | Thyrotropin [Units/volume] in Serum or Plasma | mIU/L | https://loinc.org/3016-3/ |
| 3024-7 | Thyroxine (T4) free [Mass/volume] in Serum or Plasma | ng/dL | https://loinc.org/3024-7/ |
| 3026-2 | Thyroxine (T4) [Mass/volume] in Serum or Plasma | ug/dL | https://loinc.org/3026-2/ |
| 3053-6 | Triiodothyronine (T3) [Mass/volume] in Serum or Plasma | ng/dL | https://loinc.org/3053-6/ |
| 62292-8 | 25-Hydroxyvitamin D3+25-Hydroxyvitamin D2 [Mass/volume] in Serum or Plasma | ng/mL | https://loinc.org/62292-8/ |
| 2132-9 | Cobalamin (Vitamin B12) [Mass/volume] in Serum or Plasma | pg/mL | https://loinc.org/2132-9/ |

### Mapping choices that rest on an assumption

These return `confidence="medium"` and a note.

- **Hematocrit / PCV → 4544-3** (by automated count). Reports rarely print the
  method. The loinc.org page for 4544-3 says it is the test that referral labs
  report when hematocrit alone is ordered. A centrifuged (spun) PCV is 4545-0
  (https://loinc.org/4545-0/), which labalias does not return.
- **"Blood sugar" / "FBS" / "RBS" → 1558-6 / 2345-7** (serum or plasma). The
  printed name says "blood". If the lab measured whole or capillary blood, a
  different code applies.
- **"Blood urea" → 3091-6** (urea in serum or plasma), not urea nitrogen (3094-0).

Where a LOINC term without a method exists (leukocytes 26464-8, platelets
26515-7, erythrocytes 26453-1, LDL cholesterol 2089-1), labalias uses it, so no
method is assumed.

## Unit conversions

labalias computes `canonical = value * factor + offset`. Only these conversions
exist. Same-unit spellings (for example `gm/dl` for `g/dL`, `µ` for `u`) are not
conversions and are handled in `src/labalias/units.py`.

| LOINC | From → to | Factor | Source key |
|---|---|---|---|
| 718-7 | `g/l` → g/dL | x 0.1 | `si-prefix` |
| 26464-8 | `10^9/l` → 10^3/uL | x 1 | `si-prefix` |
| 26464-8 | `/ul` → 10^3/uL | x 0.001 | `si-prefix` |
| 26464-8 | `/mm3` → 10^3/uL | x 0.001 | `si-litre` |
| 26515-7 | `10^9/l` → 10^3/uL | x 1 | `si-prefix` |
| 26515-7 | `/ul` → 10^3/uL | x 0.001 | `si-prefix` |
| 26515-7 | `/mm3` → 10^3/uL | x 0.001 | `si-litre` |
| 26515-7 | `lakh/ul` → 10^3/uL | x 100 | `lakh` |
| 26515-7 | `lakh/mm3` → 10^3/uL | x 100 | `lakh` |
| 26453-1 | `10^12/l` → 10^6/uL | x 1 | `si-prefix` |
| 26453-1 | `million/ul` → 10^6/uL | x 1 | `si-prefix` |
| 26453-1 | `million/mm3` → 10^6/uL | x 1 | `si-litre` |
| 1558-6 | `mmol/l` → mg/dL | x 18.016 | `pubchem-5793` |
| 2345-7 | `mmol/l` → mg/dL | x 18.016 | `pubchem-5793` |
| 4548-4 | `mmol/mol` → % | x 0.09148 + 2.152 | `ngsp-master-equation` |
| 2093-3 | `mmol/l` → mg/dL | x 38.67 | `pubchem-5997` |
| 2085-9 | `mmol/l` → mg/dL | x 38.67 | `pubchem-5997` |
| 2089-1 | `mmol/l` → mg/dL | x 38.67 | `pubchem-5997` |
| 2160-0 | `umol/l` → mg/dL | x 0.011312 | `pubchem-588` |
| 2160-0 | `mmol/l` → mg/dL | x 11.312 | `pubchem-588` |
| 3091-6 | `mmol/l` → mg/dL | x 6.0056 | `pubchem-1176` |
| 1975-2 | `umol/l` → mg/dL | x 0.05847 | `pubchem-5280352` |
| 3016-3 | `uiu/ml` → mIU/L | x 1 | `si-prefix` |
| 3024-7 | `pmol/l` → ng/dL | x 0.077687 | `pubchem-5819` |
| 3026-2 | `nmol/l` → ug/dL | x 0.077687 | `pubchem-5819` |
| 3053-6 | `ng/ml` → ng/dL | x 100 | `si-prefix` |
| 3053-6 | `nmol/l` → ng/dL | x 65.097 | `pubchem-5920` |
| 2132-9 | `ng/l` → pg/mL | x 1 | `si-prefix` |

### How the factors are derived

- **SI prefixes and volume.** `10^9/L = 10^3/uL` and `uIU/mL = mIU/L` follow
  from the SI prefixes (NIST). `/mm3 = /uL` follows from 1 L = 1 dm3 (NIST SP 811,
  Table 6), so 1 mm3 = 10^-6 L = 1 uL.
- **Lakh.** 1 lakh = 100,000 (Oxford Learner's Dictionaries). So 1 lakh/uL =
  100 x 10^3/uL.
- **HbA1c.** NGSP master equation, quoted from ngsp.org:
  NGSP (%) = 0.09148 x IFCC (mmol/mol) + 2.152.
- **Molar-mass conversions.** For a substance with molar mass M g/mol:
  1 mmol/L = M/10 mg/dL; 1 umol/L = M/10000 mg/dL; 1 nmol/L = M/10 ng/dL =
  M/10000 ug/dL; 1 pmol/L = M/10000 ng/dL. M is the PubChem molecular weight.
  Results may differ in the last digit from a lab's printed factor, because labs
  round their factors differently.

## Source list

| Key | What it supports | URL |
|---|---|---|
| `si-prefix` | NIST, Metric (SI) Prefixes | https://www.nist.gov/pml/owm/metric-si-prefixes |
| `si-litre` | NIST SP 811, Chapter 5, Table 6 (1 L = 1 dm3 = 10^-3 m3, so 1 mm3 = 1 uL) | https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-5-units-outside-si |
| `lakh` | Oxford Learner's Dictionaries, 'lakh' (Indian English): a hundred thousand | https://www.oxfordlearnersdictionaries.com/definition/english/lakh |
| `ngsp-master-equation` | NGSP, IFCC Standardization of HbA1c: NGSP = [0.09148 * IFCC] + 2.152 (IFCC in mmol/mol) | https://ngsp.org/ifccngsp.asp |
| `pubchem-5793` | PubChem CID 5793 (D-Glucose), molecular weight 180.16 g/mol | https://pubchem.ncbi.nlm.nih.gov/compound/5793 |
| `pubchem-5997` | PubChem CID 5997 (Cholesterol), molecular weight 386.7 g/mol | https://pubchem.ncbi.nlm.nih.gov/compound/5997 |
| `pubchem-588` | PubChem CID 588 (Creatinine), molecular weight 113.12 g/mol | https://pubchem.ncbi.nlm.nih.gov/compound/588 |
| `pubchem-1176` | PubChem CID 1176 (Urea), molecular weight 60.056 g/mol | https://pubchem.ncbi.nlm.nih.gov/compound/1176 |
| `pubchem-5280352` | PubChem CID 5280352 (Bilirubin), molecular weight 584.7 g/mol | https://pubchem.ncbi.nlm.nih.gov/compound/5280352 |
| `pubchem-5819` | PubChem CID 5819 (Thyroxine), molecular weight 776.87 g/mol | https://pubchem.ncbi.nlm.nih.gov/compound/5819 |
| `pubchem-5920` | PubChem CID 5920 (Liothyronine, T3), molecular weight 650.97 g/mol | https://pubchem.ncbi.nlm.nih.gov/compound/5920 |

## Other sources

- LOINC copyright notice: copied verbatim from https://loinc.org/license/
  (the notice paragraph), page last updated 6 August 2026, accessed 7 December 2026.
- Contributor Covenant 2.1: https://www.contributor-covenant.org/version/2/1/code_of_conduct/code_of_conduct.md
