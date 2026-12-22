<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. README and picture files outside the seal; claims narrowed to what the evidence supports

- Status: accepted
- Date: 2026-12-22

## Context

The README is the first page a reader sees. It had one picture-free layout, one language, and several sentences
that went further than the frozen evidence: a headline set against an advertisement the repository does not
contain, "NVIDIA measured ... and stopped", "every frozen figure re-derived" for a Track 2 that skips four inputs,
and a 99.04% described as "no published location" although Table 15 and Table 13 cover different populations. An
independent read of the repository (run offline, with the code executed) found the arithmetic correct and these
sentences too strong. The seal covers `code/`, `tests/`, `data/`, `output/results.json` and the three entry points;
the README, `docs/`, `NOTICE`, `pyproject.toml` and `assets/` are outside it.

## Decision

1. The README is rewritten in English, Portuguese (Brazil), Spanish, Italian and Hebrew with a banner, four finding
   cards, a chart of the five PJM prices and a terminal recording of the seal check. The pictures are drawn by
   `assets/brand/make_brand.py` from `output/results.json`; no number is typed by hand.
2. Claims follow the evidence. The headline is stated as a fact about the ledger flag (`has_power`), the
   advertisement is dropped, the Microsoft figure says what Table 15 does not account for, the PJM cap flag for
   2028/2029 is marked as a reading, the 179x of Table 1 is marked as transcribed, and the Track 2 coverage is
   listed instead of summarised.
3. Tests outside the seal lock the presentation: `assets/brand/test_brand_numbers.py` recomputes every drawn number
   from `data/`; `assets/brand/test_readme_numbers.py` checks the headline numbers, the committed seal, the expected
   test count and the numeric parity of the five languages. `pyproject.toml` lists `assets/brand` in `testpaths`
   and no longer adds a second `-q` to the one `run_all.py` passes, so the documented `N passed` line appears.
4. The quick start runs `make_provenance.py --verify` before `run_all.py`, because the latter rewrites the results
   and the seal.
5. No sealed file changed: `python make_provenance.py --verify` prints the same chain hash before and after.

## Defects that need a new version (sealed files, not edited)

- `fetch_sources.py`: the default run removes the whole `sources/` folder, also when a download failed and also
  files that were already there; its closing line claims every frozen figure was re-derived while four inputs are
  not compared (Deng Table 1, Microsoft Table 13, PJM cap flags, `power/` and `ranging/`); a digest change is
  reported but does not fail the run.
- `code/parsers.py`: the ledger projection stores `bool(entry.get("has_power"))`, which maps a missing field to false
  and the string `"false"` to true, and the projection drops benchmark and scenario.
- `code/microsoft.py`: the Latin America row is chosen by the name `Queretaro`.
- `code/eia.py`: an annual mean is computed from any non-empty set of months.
- `tests/test_pjm.py`: asserts that three auctions are flagged at the cap but not which ones, so moving the flags
  to the first and last auctions still passes; no published cap is frozen to compare with.
- `run_all.py`: writes `output/results.json` before the test of the committed results and then replaces the seal,
  so a changed data file is accepted and re-sealed when it is run alone.
- `data/SOURCES.json`: the NVIDIA systems entry has no digest (a live listing).

## Alternatives considered

- Editing the sealed files now: rejected, the seal and the article's citation of it would no longer describe what was
  published; the repository is pre-release (no DOI), so a new version can carry the changes with a new seal.
- Keeping the advertisement in the headline with a source: rejected, the ledger cannot test an efficiency claim, and
  the sentence invited that reading.
- Counting the new tests in `tests/`: rejected, `tests/*.py` is inside the chain and adding a file changes the seal.

## Consequences

- The README says less than before, on purpose, and each remaining number is tied to a file or a test.
- The defects above stay visible in a public file until the next sealed version fixes them.
- `pytest` from the repository root now collects the picture and README tests as well, so the expected count in the
  five READMEs changes when a test is added; `test_readme_numbers.py` fails until it is updated.
