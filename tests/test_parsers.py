"""Track 2 parsers: the ledger projection reads the flag strictly and keeps rows distinguishable."""

from __future__ import annotations

import json
from collections import Counter

import parsers
import pytest
from loaders import load


def _ledger(*rows: dict) -> bytes:
    """Serialise ledger rows the way MLCommons publishes them."""
    return json.dumps(list(rows)).encode()


BASE = {
    "ID": "9.9-0001",
    "Submitter": "NVIDIA",
    "Suite": "datacenter",
    "Category": "closed",
    "Accelerator": "X",
    "Model": "llama2-70b-99",
    "Scenario": "Offline",
}


def test_the_flag_is_read_as_the_ledger_states_it() -> None:
    """A real boolean passes through unchanged."""
    rows = parsers.parse_mlperf_ledger(
        _ledger({**BASE, "has_power": True}, {**BASE, "ID": "9.9-0002", "has_power": False}),
        "v9.9",
    )
    assert [r["has_power"] for r in rows] == [True, False]


@pytest.mark.parametrize("bad", ["false", "true", "", None, 0, 1])
def test_a_flag_that_is_not_a_boolean_is_refused(bad: object) -> None:
    """``bool("false")`` is true: coercing would change the published count silently."""
    with pytest.raises(ValueError, match="has_power"):
        parsers.parse_mlperf_ledger(_ledger({**BASE, "has_power": bad}), "v9.9")


def test_a_missing_flag_is_refused() -> None:
    """A row without the field is not a row without power; it is a format change."""
    with pytest.raises(ValueError, match="has_power"):
        parsers.parse_mlperf_ledger(_ledger(dict(BASE)), "v9.9")


def test_a_row_carries_model_and_scenario() -> None:
    """The submission id repeats across models and scenarios; the row must tell them apart."""
    row = parsers.parse_mlperf_ledger(_ledger({**BASE, "has_power": False}), "v9.9")[0]
    assert (row["model"], row["scenario"]) == ("llama2-70b-99", "Offline")


def test_every_frozen_row_is_one_result_line() -> None:
    """No two frozen rows share round, id, model and scenario."""
    rows = load("mlperf_submissions.json")
    counts = Counter((r["round"], r["id"], r["model"], r["scenario"]) for r in rows)
    assert len(rows) == 1971
    assert max(counts.values()) == 1
    assert all(isinstance(r["has_power"], bool) for r in rows)
