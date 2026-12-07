# Contributing to labalias

Thanks for helping. labalias is small on purpose, so small pull requests are
easiest to review: one alias group, one marker, one conversion or one test.

## Ground rules

1. **No invented codes or factors.** Every new LOINC code must be looked up on
   loinc.org (`https://loinc.org/<code>/`). Add the code, its long common name
   exactly as loinc.org shows it, and the URL to `docs/SOURCES.md`.
2. **Every unit conversion needs a public source.** Add the source to `SOURCES`
   in `src/labalias/_data.py` and to `docs/SOURCES.md`. If you cannot find one,
   do not add the conversion; add it to `docs/UNVERIFIED.md` instead.
3. **Ambiguous names return `needs_review`.** If a printed name can mean two
   different tests, add it to `AMBIGUOUS` rather than picking one.
4. **No real patient data.** Tests use made-up values only. Never paste a real
   report, name, ID or phone number into an issue, test or commit.
5. **No reference ranges or clinical advice.** labalias maps names and units only.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
ruff check .
pytest
```

Every alias in the table is tested automatically by `tests/test_aliases.py`, so
adding an alias also adds its test. Please add a conversion test with a made-up
value when you add a conversion.

## Pull requests

- Say where each code or factor came from (the URL).
- Keep unrelated formatting changes out of the diff.
- AI-assisted contributions are fine if you have read and checked every line
  and say so in the pull request.

By contributing you agree that your contribution is licensed under the MIT
licence in `LICENSE`, and you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
