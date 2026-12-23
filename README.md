<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="In the MLPerf Inference: Datacenter ledgers, 31 of 1,956 result rows carry the power flag; NVIDIA, 0 of 170." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![License: CC BY 4.0](https://img.shields.io/badge/prose-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-results_table_checked-informational.svg)](tests/)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-brightgreen.svg)](output/hash-chain.md)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18564/badge)](https://www.bestpractices.dev/projects/18564)

`0.2.0` · pre-release, no DOI yet · [github.com/ulissesflores/ai-energy-claim-provenance](https://github.com/ulissesflores/ai-energy-claim-provenance)

</div>

> [!IMPORTANT]
> **Finding.** Across the frozen MLPerf Inference: Datacenter ledgers of rounds v5.0, v5.1 and v6.0,
> **31 of 1,956 result rows** carry the ledger's power flag (`has_power`). They belong to two names in
> the `submitter` field, Fujitsu and Lenovo. NVIDIA has **170 rows, none with the flag**. In the two
> rounds before, its listings hold one `_MaxQ` system directory each (H100 in v4.0, H200 in v4.1); in
> these three, none. That is a directory name, and only the v4.1 one has its `power/` and `ranging/`
> sub-folders frozen here. The counts say what was published, not what else was measured, nor why.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="31 of 1,956 datacenter result rows with the power flag; 0 of 170 NVIDIA rows with the flag; 179x energy of Southern Pashto against English as printed in Table 1; 99.04% of Microsoft's Latin America total not accounted for by the Table 15 locations." src="assets/brand/cards-en-light.svg" width="100%">
</picture>

## The article

**Portuguese (pt-BR):** *O Brasil virou destino de data center e não mede o que eles gastam*,
published on 2026-09-04 at [ulissesflores.com/energia](https://ulissesflores.com/energia).

It is also published in English, Spanish, Italian and Hebrew:
[/energia-en](https://ulissesflores.com/energia-en) ·
[/energia-es](https://ulissesflores.com/energia-es) ·
[/energia-it](https://ulissesflores.com/energia-it) ·
[/energia-he](https://ulissesflores.com/energia-he).

This repository is the companion to that article. The code behind the article's own calculations is here. The results table says which values are
transcribed, recomputed or counted, and a test compares its numbers with the derived ones in the five
languages.

## What this contributes

1. **Five sets of numbers recomputed from primary sources**, each one a figure the article
   derives rather than repeats: the 122-language energy divide, the series of five PJM capacity
   auctions, the variation of the US residential electricity price, Microsoft's per-location
   datacenter electricity against its regional total, and the count of NVIDIA result rows with the
   power flag in the MLPerf Inference: Datacenter ledgers.
2. **A claim table.** `tests/test_article_numbers.py` holds 31 rows: a published sentence or figure
   label, the value expected and the value this code derives. The test compares the two values; the
   wording is a label and is not checked. A later edit of the article is not detected.
3. **Provenance in two directions.** A SHA-256 chain seals code, tests, frozen evidence and derived
   results; and `fetch_sources.py` goes back to the publishers, re-downloads the eleven sources and
   re-derives part of the frozen evidence from the documents (the list is under
   [Integrity](#integrity)).

## At a glance

| Set | Headline number | Primary source | What is stored here |
|---|---|---|---|
| Language-energy divide | 179x between English and Southern Pashto (Table 1, transcribed; Table 5 gives 187.8x for the same pair) | Deng et al., arXiv:2606.21869v1 | five rows of Table 5 and the Table 1 ratio; the companion dataset (CC BY-NC-SA) is absent |
| PJM capacity auctions | 28.92 -> 269.92 -> 329.17 -> 333.44 -> 325.00 USD/MW-day | PJM Base Residual Auction reports | five prices and one text anchor per price |
| US residential price | +31.7% from the 2020 mean to the 2025 mean | EIA API v2, `electricity/retail-sales` | the series as served (public domain) |
| Microsoft by location | 655,194 MWh, 99.04% of the Latin America total, not accounted for by the Table 15 locations | Microsoft 2026 Environmental Data Fact Sheet | the 29 transcribed Table 15 rows and three Table 13 totals |
| MLPerf power flag | 31 of 1,956 result rows with the flag; NVIDIA, 0 of 170 | MLCommons `summary_results.json` (v5.0, v5.1, v6.0) | a filtered projection of 1,971 rows (Apache-2.0) |

## Quick start

```bash
git clone https://github.com/ulissesflores/ai-energy-claim-provenance
cd ai-energy-claim-provenance
pip install -r requirements.txt
python make_provenance.py --verify
python run_all.py
```

`--verify` first: it compares the files with the chain recorded in `output/provenance.json`. `run_all.py` repeats that check and stops before rewriting the results or the seal if a sealed file changed; it also refuses derived results that differ from the committed `output/results.json`. A new version that changes the evidence runs `python run_all.py --reseal`, then puts the new seal in the five READMEs, redoes the recordings and runs `python run_all.py` again. The CI workflow verifies first and fails on a change to the committed files in `output/`.

Expected output:

```text
provenance verified: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f (29 files)
results written: .../output/results.json (5 conjuntos)
109 passed
provenance written: 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal recording: make_provenance.py --verify prints the verified seal, then run_all.py ends with the tests passing and the seal written." src="assets/demo/verify-light.gif" width="100%">
</picture>

To go back to the publishers instead of trusting `data/` - needs network access and `pdftotext`
(Poppler). The downloads go to a temporary folder that is deleted when the run ends; `--keep` puts them in `sources/` instead, replacing files of the same name and removing nothing else:

```bash
python fetch_sources.py
```

## Results

| # | Published in the article | Derived here | Kind |
|---|---|---|---|
| 1 | 122 languages measured | `n_languages = 122` | transcribed |
| 2 | 179x between English and Southern Pashto (Table 1) | `table_1_english_pashto_ratio = 179.0` | transcribed |
| 3 | 187.8x for the same pair (Table 5, what the figure draws) | `table_5_english_pashto_ratio = 187.81` | recomputed |
| 4 | Portuguese is the 2nd cheapest of the 122, at 1.47x English | `rank = 2`, `ratio = 1.4667` | ratio recomputed, rank frozen |
| 5 | Shan: 175x the energy, 10.6% accuracy against 94.6% for English | `ratio = 175.41`, `accuracy = 10.6` | ratio recomputed |
| 6 | The PJM series across five delivery years | `[28.92, 269.92, 329.17, 333.44, 325.00]` | transcribed |
| 7 | The jump from the first auction to the second | `+833.3%` | recomputed |
| 8 | The US residential price, 2020 to 2025 | `13.16 -> 17.33 cents/kWh`, `+31.7%` | recomputed |
| 9 | The same, November 2022 to June 2026 (two single months) | `15.55 -> 18.34 cents/kWh`, `+17.9%` | recomputed |
| 10 | 29 Microsoft locations summing to 15,931,489 MWh, 43% of the company's electricity | `located_sum = 15931489`, `share = 43.03%` | recomputed |
| 11 | 661,556 minus 6,362 is 655,194 MWh, 99.04% of the regional total | `unlocated = 655194`, `99.04%` | recomputed |
| 12 | NVIDIA: 75 + 34 + 61 = 170 datacenter result rows, 0 with the power flag | `170`, `0` | counted |
| 13 | Lenovo: 12 rows with the power flag on B200, v5.1 | `12`, `NVIDIA B200-SXM-180GB` | counted |
| 14 | v6.0: no datacenter row with the flag, 0 of 465 | `0`, `465` | counted |
| 15 | `_MaxQ` in v4.0 and v4.1 only | `v4.0: 1`, `v4.1: 1`, `v5.0/v5.1/v6.0: 0` | counted |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="PJM capacity auction clearing price in USD per MW-day: 28.92, 269.92, 329.17, 333.44 and 325.00 for delivery years 2024/2025 to 2028/2029." src="assets/brand/chart-en-light.svg" width="100%">
</picture>

Not in the article: over all submitters, the flag is on 19 of 905 rows in v5.0 (Fujitsu), 12 of 586 in
v5.1 (Lenovo) and 0 of 465 in v6.0, 31 of 1,956 in all. The ledgers list 40 names as submitter.

Section-by-section reasoning, including what each number would take to move, is in
[`docs/findings.md`](docs/findings.md).

## What is and isn't claimed

**Claimed.** That the values above are what the cited documents contain, as retrieved on the dates
recorded in `data/SOURCES.json`, and that the arithmetic turning them into the article's sentences is
the arithmetic in `code/`.

**Not claimed.**

- Nothing about intent or about what was measured. A row lacks the power flag if no power result was
  submitted, accepted or published with it; the ledger does not say which. The projection keeps a
  boolean, not the power values, and refuses a row whose flag is missing or is not a boolean.
- The 1,971 frozen rows are 1,971 result lines, each told apart by submission ID, model and scenario; the
  170 NVIDIA rows belong to 21 submission IDs and Lenovo's 12 to two. Twelve v5.0 rows are labelled
  `datacenter,edge` and fall outside the exact datacenter count.
- `_MaxQ` is a directory name under `closed/NVIDIA/results`; another name could hide a power run.
  Only the v4.1 H200 directory has its `power/` and `ranging/` sub-folders frozen.
- Microsoft: Table 15 covers owned, operationally controlled datacenters and leaves out locations that collectively represent less than 1% of the total; Table 13 is a broader regional total. The 655,194 MWh is what the Table 15
  locations do not account for, not proof that no location was published anywhere. Why Brazil is
  absent is not stated by the document.
- PJM: the 2026/2027 and 2027/2028 reports state that prices cleared at the cap; the 2028/2029 text
  frozen here says all four zones cleared at $325.00 and does not itself name the cap. The test checks which three auctions are flagged; it does not compare them with a published cap.
- Ratios between languages come from one model (Qwen3-8B), one benchmark (Belebele) and one GPU;
  nothing here tests whether they hold for other models or hardware, and no absolute figure travels
  to production systems. The preprint has not been peer reviewed.
- EIA: "17.9%" compares two single months (November 2022 and June 2026), not annual means.
- Benchmarks outside MLPerf Inference: Datacenter (Green500, SPECpower, other MLPerf suites) were not
  examined.

**Frozen.** `data/` is what publishers said on a date, not a live feed. A moved report or an unexpected digest
turns Track 2 red. So does a missing EIA month or a changed NVIDIA listing; a month the EIA revised is only reported. The Deng companion dataset and
the paper text are deliberately absent, so the "second cheapest of 122" ordering verifies in Track 2
only - see [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Integrity

```text
chain_hash = 047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f
```

One SHA-256 chain over 29 files: the three entry points, `code/`, `tests/`, `data/` and
`output/results.json`. Recompute and compare:

```bash
python make_provenance.py --verify
```

The check shows that these files match the recorded chain; it does not authenticate who wrote them, when
a source was read, or that a value is right. The per-file links are in
[`output/hash-chain.md`](output/hash-chain.md). The lockfile, the Python version, the documentation,
the README files, `pyproject.toml` and everything under `assets/` are outside the chain, so the seal
survives a change of machine.

Track 2 (`fetch_sources.py`) re-derives the MLPerf ledger rows, the NVIDIA system names, the energy,
accuracy and rank of five languages of the Deng Table 5, the electricity of each Microsoft Table 15
location, the PJM prices and the EIA series. It does **not** re-check the Deng Table 1 ratio, the
Microsoft Table 13 totals, the country of each location, the PJM cap flags or the `power/` and
`ranging/` directories.

## Layout

```text
run_all.py             offline: results -> tests -> provenance seal
make_provenance.py     builds and --verify's the SHA-256 chain
fetch_sources.py       Track 2: re-download the primaries and re-derive data/
code/                  one module per set, plus the raw-source parsers
data/                  frozen evidence + SOURCES.json (URL, licence, digest)
tests/                 published numbers, the claim table, determinism
assets/brand/          banner, cards and chart in five languages, drawn from the results
assets/demo/           terminal recordings of the seal check
output/                results.json, provenance.json, hash-chain.md
docs/findings.md       what each number means and what would move it
docs/adr/              decisions, including what the seal covers
```

## Author

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f2937.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-005580.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

No DOI yet: `0.2.0` is a pre-release without a DOI; the DOI comes with a later release. Until then, cite the commit you ran (`git rev-parse HEAD`).

```bibtex
@software{flores_ai_energy_claim_provenance_2026,
  author  = {Flores, Carlos Ulisses},
  title   = {ai-energy-claim-provenance: recomputation and provenance for the
             self-calculated figures in "O Brasil virou destino de data center
             e não mede o que eles gastam"},
  year    = {2026},
  version = {0.2.0},
  url     = {https://github.com/ulissesflores/ai-energy-claim-provenance}
}
```

Once the DOI exists, prefer the **concept DOI** to cite the project as a whole - it always resolves
to the latest version - and the **version DOI** to cite the exact state you ran. Machine-readable
metadata lives in [`CITATION.cff`](CITATION.cff), [`codemeta.json`](codemeta.json) and
[`.zenodo.json`](.zenodo.json).

## License

Code is [Apache-2.0](LICENSES/Apache-2.0.txt); prose and documentation are
[CC BY 4.0](LICENSES/CC-BY-4.0.txt). Third-party terms, and what is and is not redistributed from
each source, are in [`NOTICE`](NOTICE); the data taken from other publishers stays under their terms.

## References

- Deng et al., *The Language-Energy Divide*, [arXiv:2606.21869v1](https://arxiv.org/abs/2606.21869v1) (preprint)
- MLCommons, [MLPerf Inference: Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)
- Microsoft, [2026 Environmental Data Fact Sheet](https://aka.ms/SustainabilityFactsheet2026)
- PJM Interconnection, [Base Residual Auction reports](https://www.pjm.com/markets-and-operations/rpm)
- U.S. Energy Information Administration, [Open Data API](https://www.eia.gov/opendata/)
- Lawrence Berkeley National Laboratory, *2025 United States Data Center Energy Usage Report*, [DOI 10.71468/P1RP4F](https://doi.org/10.71468/P1RP4F)
