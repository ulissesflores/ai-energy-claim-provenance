# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-12-22

Pre-release without a DOI (GitHub pre-release v0.2.0); the DOI comes with a later release. Fixes the defects the previous version listed in ADR 0004; the
sealed files changed, so the seal is new. No published number changed.

### Changed

- `fetch_sources.py` downloads into a temporary directory and never removes anything under
  `sources/`; an unexpected change of a source digest now fails the run; the closing line lists
  what is not compared with the publishers.
- Track 2 no longer fails when the EIA revises a published month: it lists the revisions and the effect on
  the 2020 to 2025 variation (31.72 percent frozen, 31.21 percent live on 2026-12-22), and fails only if a
  frozen month disappears.
- The MLPerf ledger projection reads `has_power` strictly (a missing or non-boolean value raises
  instead of becoming true or false) and keeps `model` and `scenario`, so each frozen row is one
  result line.
- Latin America in the Microsoft figures is selected by country, not by the name of one location.
- An annual EIA mean requires all twelve months.
- `run_all.py` verifies the committed seal first and refuses derived results that differ from the
  committed file; `--reseal` is for a new version.
- The registry records a digest for the live NVIDIA listing (of the frozen copy); the PJM cap flags
  are tested by position.
- Metadata: no release date written before the release existed; `.zenodo.json` is closed with a
  description.

## [0.1.0] - 2026-09-04

Pre-DOI. No GitHub release was made for 0.1.0; the first GitHub release is v0.2.0, a pre-release without a DOI.

### Added

- Five conjuntos, one module each under `code/`: the 122-language energy divide
  (Deng et al.), the five PJM capacity auctions, the US residential electricity
  price variation (EIA), Microsoft datacenter electricity by location against
  its regional total, and measured power in MLPerf Inference: Datacenter.
- `tests/test_article_numbers.py`: every self-calculated number the article
  publishes, as a table of claim to assertion - 31 rows.
- `run_all.py`: results, tests and provenance in one offline entry point.
- `make_provenance.py`: SHA-256 chain over code, tests, frozen evidence and
  derived results, with `--verify`.
- `fetch_sources.py`: Track 2 - downloads every primary source, reports digest
  drift and re-derives the frozen evidence from the published documents.
- `data/SOURCES.json`: registry of the eleven primary sources with URL, licence,
  digest at retrieval and what is or is not redistributed.

### Notes

- The companion dataset of Deng et al. (CC BY-NC-SA 4.0) is not redistributed;
  only the rows the article cites, plus ranks derived from the full table.
- Two URLs recorded during the reporting had to be corrected against the
  publisher: the PJM 2025/2026 and 2028/2029 auction reports do not follow the
  `-bra-report.pdf` pattern of the other two.
