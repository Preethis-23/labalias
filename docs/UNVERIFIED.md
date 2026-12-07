# Not shipped: could not be verified

labalias only ships codes and conversions that have a public source listed in
[SOURCES.md](SOURCES.md). The items below were considered for v0.1 and left out,
because a source could not be read or confirmed on 7 December 2026. Until each
one is verified, labalias returns `needs_review=True` for it instead of guessing.

## Unit conversions

| Item | Why it is not shipped | What labalias does now |
|---|---|---|
| Triglycerides mmol/L → mg/dL | Triglyceride is a mixture, so there is no single molar mass. No public source stating the factor was found and read. | `mmol/L` input → `needs_review` |
| 25-OH vitamin D nmol/L → ng/mL | The NIH Office of Dietary Supplements fact sheet gives paired values (for example 50 nmol/L and 20 ng/mL) but no stated factor. The test measures D2 + D3, which have different molar masses, so a single molar-mass factor would be an approximation. | `nmol/L` input → `needs_review` |
| Vitamin B12 pmol/L → pg/mL | Cobalamin has more than one form with different molar masses. No public source stating the factor was read. | `pmol/L` input → `needs_review` |
| Urea nitrogen (BUN) mmol/L → mg/dL | No public source for this conversion was read. | `mmol/L` input → `needs_review` |
| `IU/L` as the same unit as `U/L` for ALT, AST, ALP | Commonly printed for the same thing, but the IUPAC Gold Book page on the enzyme unit could not be read (bot check), so no source was read. | `IU/L` input → `needs_review` |
| `mU/L` as the same unit as `mIU/L` for TSH | Same IU vs U question as above. | `mU/L` input → `needs_review` |
| `gm%` / `g%` for haemoglobin, `mg%` for chemistry | Widely printed on Indian reports to mean per 100 mL. No source read for this usage. | `needs_review` |
| `K/uL`, `thou/cumm` style spellings for counts | No source was read for these abbreviations. | `needs_review` |
| Hematocrit `L/L` → `%` | Simple fraction-to-percent, but no source was read for it in this round. | `L/L` → `needs_review` |

## Markers considered and left for later

These have codes that were seen on loinc.org or the NLM LOINC API, but were left out of v0.1 to keep the
table at 25 and avoid method guesses. They are good first issues (see
[STARTER_ISSUES.md](STARTER_ISSUES.md)).

| Name on report | Candidate LOINC | Why not in v0.1 |
|---|---|---|
| LDL cholesterol (calculated) | 13457-7 | Kept v0.1 to the method-less LDL term 2089-1. |
| LDL cholesterol (direct) | 18262-6 | Same. |
| MCV | 787-2 (automated), 30428-7 (method not stated) | Table size. |
| Hematocrit by centrifuge (spun PCV) | 4545-0 | Needs a way to tell spun PCV from automated hematocrit. |
| 25-OH vitamin D3 only | 1989-3 | Reports rarely say D3 only; risk of wrong mapping. |

Not looked up yet (no code is claimed here): post-prandial glucose (PPBS),
ultrasensitive / 3rd-generation TSH, free T3, direct and indirect bilirubin,
the individual DLC lines (neutrophils, lymphocytes, etc.), ESR, uric acid,
calcium, sodium and potassium.

## Contributor Covenant contact

`CODE_OF_CONDUCT.md` is the official Contributor Covenant 2.1 text, unchanged. It
still contains the placeholder `[INSERT CONTACT METHOD]`. The maintainer must
choose a contact method before the repository is made public.
