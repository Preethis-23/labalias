# Starter issues (drafts)

Drafts only. None of these has been opened. Each is a small, real task. Labels
are suggestions: `good first issue`, `help wanted`, `aliases`, `tests`,
`markers`, `units`, `docs`.

Every issue that adds a code or a factor carries the same rule: look it up on a
public source, record the URL in `docs/SOURCES.md`, and do not guess.

---

### 1. Find a public source for `IU/L` = `U/L` (ALT, AST, ALP)

**Labels:** `units`, `help wanted`

Many Indian reports print liver enzymes in `IU/L`. labalias currently returns
`needs_review` for `IU/L` because no public source was read that says it is the
same unit as `U/L` (see `docs/UNVERIFIED.md`). Find an authoritative public source
(for example IUPAC or IFCC) that states the relationship. If it confirms they are
the same, add `"iu/l"` to `_ENZYME_UNITS` with that source, plus a test.

### 2. Add LDL cholesterol (calculated), LOINC 13457-7

**Labels:** `markers`, `good first issue`

Reports often print "LDL Cholesterol (Calculated)". Confirm 13457-7 on
https://loinc.org/13457-7/, add it with aliases such as `ldl cholesterol calculated`
and `calculated ldl`, add the source row to `docs/SOURCES.md`, and check no alias
collides with the method-less LDL term 2089-1.

### 3. Add LDL cholesterol (direct), LOINC 18262-6

**Labels:** `markers`, `good first issue`

Same as issue 2, for "Direct LDL". Confirm the code on loinc.org first.

### 4. Add MCV

**Labels:** `markers`, `good first issue`

Add mean corpuscular volume. Decide between 787-2 (by automated count) and
30428-7 (method not stated) and explain the choice in `docs/SOURCES.md`. Canonical
unit `fL`. No conversion needed.

### 5. Look up and add post-prandial glucose (PPBS)

**Labels:** `markers`, `help wanted`

"PPBS" / "Post prandial blood sugar" is very common on Indian reports. Find the
right LOINC term on loinc.org (the time after the meal matters, and reports do not
always print it). If the time is not printed, the name may belong in `AMBIGUOUS`
instead. Do not add a code that has not been checked on loinc.org.

### 6. Handle "Bilirubin Direct" and "Bilirubin Indirect"

**Labels:** `markers`, `aliases`

labalias marks plain "Bilirubin" as ambiguous and maps only total bilirubin.
Look up the direct and indirect bilirubin terms on loinc.org and add them, with
aliases such as `direct bilirubin`, `d bil`, `conjugated bilirubin`.

### 7. Support `gm%` for haemoglobin, with a source

**Labels:** `units`, `help wanted`

Indian CBC reports often print haemoglobin as `gm%`, meaning grams per 100 mL.
Find a public source that defines this usage. If found, add `"g%"`/`"gm%"` as a
same-unit spelling of `g/dL` for 718-7, plus tests.

### 8. Find a cited factor for triglycerides mmol/L → mg/dL

**Labels:** `units`, `help wanted`

`docs/UNVERIFIED.md` explains why this is not shipped. Find a public source that
states the factor used for serum triglycerides. Add it only with that source.

### 9. Find a cited factor for 25-OH vitamin D nmol/L → ng/mL

**Labels:** `units`, `help wanted`

Same as issue 8, for vitamin D (LOINC 62292-8). The source must state a factor
for total 25-hydroxyvitamin D, not only paired example values.

### 10. Add more printed spellings from your own (made-up) examples

**Labels:** `aliases`, `good first issue`

If your local labs print a name labalias does not know (for example
`Haemoglobin (Hb)` or `S.G.P.T.`), add it as an alias for the right marker. Use
the name only; never paste a real report. The alias tests run automatically.

### 11. Decide how to handle dotted abbreviations like `S.G.O.T.`

**Labels:** `aliases`, `discussion`

`S.G.O.T.` becomes `s g o t` after punctuation is removed, and the leading `s` is
then read as "serum". It is currently unmatched (needs review). Propose a safe rule,
for example collapsing single letters separated by dots, with tests showing it
cannot create a wrong match.

### 12. Add a test that the README examples run

**Labels:** `tests`, `good first issue`

Add a test (or a doctest step in CI) that runs the Python examples in
`README.md`, so the README cannot drift from the code.

### 13. Add `K/uL` and `thou/cumm` count spellings, with a source

**Labels:** `units`, `help wanted`

Analyzer printouts use `K/uL`. Find a source that defines `K` as 10^3 in this
context, then add it as a same-unit spelling of `10^3/uL` with tests.
