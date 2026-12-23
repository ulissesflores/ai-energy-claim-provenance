# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the frozen evidence.

Purpose
-------
``make_brand.py`` reads the pictures' numbers from ``output/results.json``. This test recomputes
them from the frozen files in ``data/`` (the MLPerf rows, the Microsoft locations, the PJM prices
and the printed Deng ratio) and compares them with ``facts.json`` and with the text of the
generated images.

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
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402


def _data(name: str):
    """Return one frozen evidence file."""
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def test_mlperf_counts_come_from_the_frozen_rows() -> None:
    """31 of 1,956 datacenter rows flagged, 19 Fujitsu and 12 Lenovo; 0 of 170 for NVIDIA."""
    rows = [r for r in _data("mlperf_submissions.json") if r["suite"] == "datacenter"]
    flagged = [r["submitter"] for r in rows if r["has_power"]]
    f = make_brand.measure()
    assert f["all_rows"] == len(rows) == 1956
    assert f["all_power"] == len(flagged) == 31
    assert {name: flagged.count(name) for name in flagged} == {"Fujitsu": 19, "Lenovo": 12}
    assert len({r["submitter"] for r in rows}) == 40
    assert f["nvidia_rows"] == sum(1 for r in rows if r["submitter"] == "NVIDIA") == 170
    assert f["nvidia_power"] == flagged.count("NVIDIA") == 0


def test_texts_fit_the_pictures() -> None:
    """The banner text wraps to at most two lines and a card label to three."""
    facts = make_brand.measure()
    for lang in make_brand.LANGS:
        width = 26 if make_brand.MARKS[lang]["rtl"] else 30
        for label in make_brand.SPEC["text"][lang]["cards"]:
            assert len(make_brand.wrap(label, width)) <= 3, (lang, label)
        tag = make_brand.SPEC["text"][lang]["tag"].format(**make_brand._vars(facts, lang))
        width = 66 if make_brand.MARKS[lang]["rtl"] else 78
        assert len(make_brand.wrap(tag, width)) <= 2, (lang, tag)


def test_microsoft_share_is_the_published_subtraction() -> None:
    """Regional total minus the located Latin America rows, as a share of the regional total."""
    ms = _data("microsoft_fy25.json")
    f = make_brand.measure()
    assert f["unlocated_pct"] == 99.04
    located = sum(
        r["electricity_mwh"] for r in ms["table_15_locations"] if r["country"] == "Mexico"
    )
    assert located == 6362
    total = ms["table_13"]["latin_america_mwh_fy25"]
    assert total - located == 655194
    assert round(100 * (total - located) / total, 2) == f["unlocated_pct"]


def test_pjm_prices_and_deng_ratio_are_the_frozen_ones() -> None:
    """The five clearing prices and the printed Southern Pashto to English ratio."""
    f = make_brand.measure()
    prices = [a["price_usd_mw_day"] for a in _data("pjm_auctions.json")["auctions"]]
    assert prices == [f[k] for k in sorted(k for k in f if k.startswith("pjm_"))]
    assert prices == [28.92, 269.92, 329.17, 333.44, 325.0]
    assert f["pashto_ratio"] == 179.0


def test_committed_facts_are_current() -> None:
    """``facts.json`` equals what ``measure()`` returns now."""
    committed = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
    assert committed == make_brand.measure()


def test_images_show_the_numbers() -> None:
    """Every card and chart row, in every language and theme, prints the number it claims."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for card in make_brand.SPEC["cards"]:
                assert card["value"](f, lang) in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for key in ("pjm_2024", "pjm_2025", "pjm_2026", "pjm_2027", "pjm_2028"):
                assert make_brand.fmt(f[key], lang, 2) in chart
