# Hash chain

`chain_hash` = `047d8544bdfa0e14f50672e79ed661117b5a66afc8c01f923ba25723cb2e508f`

Recompute with `python make_provenance.py --verify`.

| # | File | SHA-256 | Chain after |
|---|---|---|---|
| 1 | `code/deng.py` | `b76f7b27576c59c1...` | `a8ec1ce0890cafd5...` |
| 2 | `code/eia.py` | `c606ca9852cad2f4...` | `96dcd22b422df0e8...` |
| 3 | `code/loaders.py` | `21431e5caadbf259...` | `861bcfbe16991ce4...` |
| 4 | `code/microsoft.py` | `6dd887f17fc7a162...` | `5a8b5b32daa56366...` |
| 5 | `code/mlperf.py` | `de8832491dbf2b93...` | `988ab10c38da1a35...` |
| 6 | `code/parsers.py` | `db68b0d5cd057549...` | `87c383566a5b7ce3...` |
| 7 | `code/pjm.py` | `3d7b3d526cf71dfc...` | `cdb38d651252e95c...` |
| 8 | `code/results.py` | `0a107539dbc4c7a1...` | `24f5a709186a198d...` |
| 9 | `data/SOURCES.json` | `4cc3afafdb5f1749...` | `d63b0d927f5a27ad...` |
| 10 | `data/deng_languages.json` | `b38a43090a3a7333...` | `ea5bb5bfe38dee1b...` |
| 11 | `data/eia_retail_price_residential_us.json` | `c7be56ab0f526b00...` | `aaf9cbb5e2cf4b01...` |
| 12 | `data/microsoft_fy25.json` | `f17640f6f4991bd1...` | `c6e9c15c9a020971...` |
| 13 | `data/mlperf_nvidia_systems.json` | `3ee3d89a198d3435...` | `564d8582a1ab9c45...` |
| 14 | `data/mlperf_submissions.json` | `48cf926f91e89aa3...` | `f811e1d66414e4af...` |
| 15 | `data/pjm_auctions.json` | `293d348914b648b5...` | `c03ea558cbb4eb9b...` |
| 16 | `fetch_sources.py` | `32d7fed45c60c4a5...` | `598c38ad0124650f...` |
| 17 | `make_provenance.py` | `9a73665e4af6e71c...` | `570d2b98ef859c85...` |
| 18 | `output/results.json` | `81e91fa47f8126e1...` | `50af0963c7b188f6...` |
| 19 | `run_all.py` | `bada825dfe5bda08...` | `8f530bdad01bfe51...` |
| 20 | `tests/test_article_numbers.py` | `a06469b62a3bdca4...` | `790f9cbf13ff4de1...` |
| 21 | `tests/test_deng.py` | `e498014078e4cd95...` | `35948bc073fe2360...` |
| 22 | `tests/test_determinism.py` | `979b103a57c17358...` | `46788fee8a21b4e5...` |
| 23 | `tests/test_eia.py` | `e026a914af063f17...` | `d5c0a07a4a526967...` |
| 24 | `tests/test_microsoft.py` | `2dab7470079fa5f8...` | `07c84da550ca2ea3...` |
| 25 | `tests/test_mlperf.py` | `77710fd3796e6fc7...` | `ad9c4d7d30ea93c9...` |
| 26 | `tests/test_parsers.py` | `e3fd96128e796a57...` | `72ff84130c33ad81...` |
| 27 | `tests/test_pjm.py` | `6ea198938e97fb3a...` | `8c830a1e6b8e5f98...` |
| 28 | `tests/test_sources.py` | `adbbc6f65f4a1f52...` | `31ba1ad978f7f135...` |
| 29 | `tests/test_track2_and_reseal.py` | `0e87d512e03f59d8...` | `047d8544bdfa0e14...` |

## Informational (NOT hashed)

- requirements.lock
- python version and platform
- everything under .github/, docs/ and the Markdown at the root

The Python version and the operating system are deliberately absent from
this file as well as from the chain: the seal must survive a change of
machine, and so must this document. The environment that produced the
committed seal is recorded verbatim in `requirements.lock`.
