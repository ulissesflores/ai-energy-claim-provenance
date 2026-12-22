<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 5. Version 0.2.0 fixes the sealed-file defects; Track 2 tolerates revised EIA months; `run_all.py` needs `--reseal`

- Status: accepted
- Date: 2026-12-22

## Context

ADR 0004 listed defects in files under the seal and left them for a new version. This version fixes them, which
changes the sealed files and therefore the seal. No published number changes: `output/results.json` is
byte-identical to the previous version.

## Decision

1. The MLPerf ledger projection reads `has_power` strictly and keeps `model` and `scenario`; the frozen file is
   regenerated from the three ledgers (digests checked against the registry). The 1,971 rows are now 1,971 distinct
   result lines.
2. Latin America is selected by country; an annual EIA mean requires twelve months; the PJM test pins which three
   auctions carry the cap flag; the registry records the digest of the frozen NVIDIA listing.
3. Track 2 downloads into a temporary folder and never removes `sources/`; an unexpected digest change fails the run;
   the closing line lists what is not compared.
4. **Track 2 does not fail when the EIA revises a month already frozen.** The EIA revises recent months; on
   2026-12-22, 15 of the 306 frozen months differed (the 2020 to 2025 variation is 31.72 percent on the frozen series
   and 31.21 percent on the live one). Failing would make the check red for a reason that is not an error in this
   repository. The run lists every revision and prints the effect; it fails if a frozen month disappears. The frozen
   file is not edited: it is the evidence as retrieved on 2026-09-04.
5. **`run_all.py` verifies the committed seal first and refuses results that differ from the committed file;**
   `--reseal` is the explicit way to publish a new version. Alternative rejected: keeping the old behaviour and
   relying on CI, because running the script alone silently accepted any edit of the data.

## Consequences

- A change to a sealed file now needs `python run_all.py --reseal`, a new hash in the five READMEs and new recordings.
- The "2020 to 2025" figure in the article follows the frozen file; a reader who re-fetches the series gets "about 31"
  where the article says "about 32". This is stated in `docs/findings.md`.
- Tests that cover these behaviours live in `tests/` and are inside the seal.
