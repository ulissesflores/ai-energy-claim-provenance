# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers printed in the five README files to the derived results and the frozen data.

Purpose
-------
The README files state numbers in prose and tables. This test checks that the headline values
equal what ``output/results.json`` and ``data/`` give, that the seal in the text is the committed
seal, that the expected test count is the real one, and that all five languages carry the same
numbers.

How to run
----------
``python -m pytest`` from the repository root (``assets/brand`` is in ``testpaths``).

Status
------
Presentation checks; the numbers of the study are locked by ``tests/test_article_numbers.py``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/ai-energy-claim-provenance
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
ISOLATES = dict.fromkeys(map(ord, "\u2066\u2067\u2068\u2069\u200e\u200f"))


def _text(lang: str) -> str:
    """Return one README with the bidirectional isolates removed."""
    return (ROOT / FILES[lang]).read_text(encoding="utf-8").translate(ISOLATES)


def _numbers(lang: str) -> set[str]:
    """Return the numeric tokens of one README (links and seal removed, point as decimal)."""
    t = re.sub(r"\]\([^)]*\)", "](x)", _text(lang))
    t = re.sub(r"[0-9a-f]{64}", "SEAL", t)
    t = re.sub(r"(?<=\d)[,.](?=\d{3}\b)", "", t)
    if lang != "en" and lang != "he":
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)
    return set(re.findall(r"\d+(?:\.\d+)?", t))


def _results() -> dict:
    """Return the derived results."""
    return json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))


def test_headline_numbers_are_the_derived_ones() -> None:
    """The English README prints the values ``results.json`` gives."""
    r, t = _results(), _text("en")
    ml, ms = r["mlperf_power"], r["microsoft_locations"]
    assert ml["nvidia_datacenter_rows_total"] == 170
    assert ml["nvidia_datacenter_rows_with_power_total"] == 0
    assert ml["lenovo_v51_power_rows"] == 12
    assert ml["rounds"]["v6.0"]["datacenter_rows"] == 465
    assert round(ms["latin_america_unlocated_pct"], 2) == 99.04
    assert ms["latin_america_unlocated_mwh"] == 655194
    assert round(ms["located_share_of_company_pct"], 2) == 43.03
    assert round(r["eia_prices"]["pct_change_2020_to_2025"], 1) == 31.7
    assert round(r["eia_prices"]["pct_change_since_chatgpt_launch"], 1) == 17.9
    assert round(r["pjm_auctions"]["pct_increase_2024_25_to_2025_26"], 1) == 833.3
    for shown in ("170", "465", "99.04", "655,194", "43.03", "31.7", "17.9", "833.3", "15,931,489"):
        assert shown in t


def test_row_structure_numbers_come_from_the_frozen_rows() -> None:
    """1,971 rows, one result line each, 21 NVIDIA IDs, two Lenovo IDs, twelve mixed-suite rows."""
    rows = json.loads((ROOT / "data" / "mlperf_submissions.json").read_text(encoding="utf-8"))
    nvidia = [r for r in rows if r["submitter"] == "NVIDIA" and r["suite"] == "datacenter"]
    lenovo = [r for r in rows if r["submitter"] == "Lenovo" and r["has_power"]]
    assert len(rows) == 1971
    assert len({(r["round"], r["id"], r["model"], r["scenario"]) for r in rows}) == 1971
    assert len({r["id"] for r in nvidia}) == 21
    assert len({r["id"] for r in lenovo}) == 2
    assert sum(1 for r in rows if r["suite"] == "datacenter,edge") == 12
    t = _text("en")
    for shown in ("1,971", "21 submission IDs", "Twelve v5.0 rows"):
        assert shown in t


def test_seal_in_the_text_is_the_committed_seal() -> None:
    """Every README that prints a chain hash prints the one in ``output/provenance.json``."""
    seal = json.loads((ROOT / "output" / "provenance.json").read_text(encoding="utf-8"))
    for lang in FILES:
        t = _text(lang)
        assert seal["chain_hash"] in t, lang
        assert set(re.findall(r"[0-9a-f]{64}", t)) == {seal["chain_hash"]}, lang
        assert f"{seal['n_files']} " in t or f"{seal['n_files']}\n" in t, lang


def test_expected_test_count_is_the_real_one() -> None:
    """The quick start and ``REPRODUCIBILITY.md`` show the count a plain ``pytest`` collects."""
    out = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    count = re.search(r"(\d+) tests? collected", out)
    assert count is not None
    for lang in FILES:
        assert f"{count.group(1)} passed" in _text(lang), lang
    reproducibility = (ROOT / "REPRODUCIBILITY.md").read_text(encoding="utf-8")
    assert f"{count.group(1)} passed" in reproducibility


def test_the_five_languages_carry_the_same_numbers() -> None:
    """Same numeric tokens in every README (decimal marks normalised)."""
    base = _numbers("en")
    for lang in ("pt-BR", "es", "it", "he"):
        other = _numbers(lang)
        assert not base - other, (lang, sorted(base - other))
        assert not other - base, (lang, sorted(other - base))


def test_every_readme_has_the_selector_and_the_pictures() -> None:
    """Language selector, banner, cards, chart and recording in each language and both themes."""
    for lang, name in FILES.items():
        t = (ROOT / name).read_text(encoding="utf-8")
        for target in FILES.values():
            if target != name:
                assert f"]({target})" in t, (lang, target)
        for kind in ("banner", "cards", "chart"):
            for theme in ("light", "dark"):
                assert f"assets/brand/{kind}-{lang}-{theme}.svg" in t, (lang, kind, theme)
        assert "assets/demo/verify-light.gif" in t and "assets/demo/verify-dark.gif" in t
