# Reproducibility

Two tracks. Track 1 is offline and takes seconds; Track 2 goes back to the
publishers and takes a few minutes. Track 1 shows that the code gives the
published numbers from the frozen evidence; Track 2 shows that part of that
evidence still matches the sources. Neither re-measures anything.

## Two seals

This repository holds two different kinds of thing, and conflating them would be
dishonest:

| Kind | What it means | Where it lives |
|---|---|---|
| **Derivation** | Arithmetic over frozen evidence. Fully reproducible, forever, offline. | `code/`, `output/results.json` |
| **Frozen evidence** | What a publisher said on a given date. Re-derivable from the source while the source is served, and never again after that. | `data/` |

A publisher can move a report, revise a table or take a page down. When that
happens the derivation stays valid and Track 2 goes red - which is the correct
signal, not a bug. Every entry in `data/SOURCES.json` records the SHA-256 of the
file as retrieved, except the live GitHub directory listing of NVIDIA systems
(`"sha256": null`, with the digest of the frozen copy in `frozen_file_sha256`), so drift is visible rather than silent. An unexpected change of a digest fails Track 2, and so does a re-derived value that differs; only a source marked `drift_expected` is reported without failing.

## Track 1 - offline replication

```bash
git clone https://github.com/ulissesflores/ai-energy-claim-provenance
cd ai-energy-claim-provenance
pip install -r requirements.txt
python run_all.py
```

`run_all.py` starts by verifying the committed seal and stops before rewriting the results or the seal if a sealed file changed. It then derives the numbers, refuses them if they differ from the committed `output/results.json`, runs the test suite against the values published in the article, and rebuilds the provenance seal (to the same hash, since nothing changed). A new version that changes a sealed file (code, tests or evidence) is the one case for `python run_all.py --reseal`, which skips the first two checks and rewrites `output/results.json` and the seal; the new seal then goes into the five READMEs and the recordings. The CI workflow verifies first and fails on a change to the committed files in `output/`:

```bash
python make_provenance.py --verify
python run_all.py
```

Expected tail of the second command:

```text
109 passed
provenance written: <chain_hash>
```

## Track 2 - re-derivation from the primary sources

```bash
python fetch_sources.py          # add --keep to inspect the downloads
```

Needs network access and `pdftotext` (Poppler) for the six PDF sources (the
Deng preprint, the Microsoft fact sheet and four PJM reports). It downloads
every entry of `data/SOURCES.json`, reports digest drift, re-parses each
document with the parsers in `code/parsers.py` and compares the result against
the frozen evidence. Downloads land in a temporary folder that is deleted at the end; with `--keep` they land in `sources/` (gitignored) instead, replacing files of the same name. Nothing that already exists in `sources/` is removed.

What it compares: the MLPerf ledger rows, the NVIDIA system directory names, the
energy, accuracy and rank of the five frozen languages in Table 5 of Deng et al., the
electricity of each Microsoft Table 15 location, the PJM clearing prices and the EIA series. What it does **not** compare: the Deng Table 1 ratio,
the Microsoft Table 13 totals and the country assignment of locations, the PJM
cap flags, and the `power/` and `ranging/` sub-directories of the `_MaxQ`
evidence. Its closing line lists them, except the country assignment.

Two sources drift by design and are marked `drift_expected` in the registry:

- **EIA** appends a month at a time, so its digest changes; the check requires every already-frozen month to still be present, lists the months the EIA has revised since the series was frozen and prints the effect on the 2020 to 2025 variation. A revision does not fail the run; a vanished month does.
- **The GitHub API listing** of NVIDIA result directories has no stable digest;
  the check requires the listing to equal the frozen one, which keeps `_MaxQ` only in v4.0 and v4.1; the registry records the digest of the frozen copy so a silent edit of it is caught by a test. Only the v4.1 H200 entry has its `power/` and `ranging/`
  sub-folders frozen; the listing also contains a log and a CSV file next to the
  system directories.

## What cannot be re-run

- **The measurements themselves.** Nothing here re-measures energy. Deng et al.
  ran open models on an academic L40S GPU with a hardware counter; MLCommons
  submitters ran their own systems; Microsoft metered its own datacenters. This
  repository recomputes what those parties published, and nothing more.
- **The state of a source before it changed.** If PJM replaces a report, the
  recorded digest proves what was read on 2026-09-02; it cannot restore the file.
- **The full 122-language table.** The companion dataset of Deng et al. is
  licensed CC BY-NC-SA 4.0 and is not redistributed here, nor is the paper text.
  Only the rows the article cites are frozen, plus the ranks derived over all
  122. The claim that Portuguese is the second cheapest of the 122 therefore
  verifies in **Track 2 only**, where the paper is fetched and the whole table
  re-parsed; Track 1 asserts the frozen rank, not the ordering that produced it.

## Determinism

No random number generator, no clock and no network call takes part in the
derivation, so there is no seed to fix. `tests/test_determinism.py` asserts that
two consecutive builds agree and that `output/results.json` still matches a
fresh run.
