"""The source registry: every entry is pinned by a digest, or says why it is not."""

from __future__ import annotations

import hashlib
from pathlib import Path

from loaders import load

DATA = Path(__file__).resolve().parent.parent / "data"
SOURCES = load("SOURCES.json")["sources"]


def test_every_source_has_a_digest_or_an_explicit_reason() -> None:
    """A source without a digest must be a live listing that records what stands in for it."""
    for entry in SOURCES:
        if entry.get("sha256"):
            continue
        assert entry.get("drift_expected") is True, entry["id"]
        assert entry.get("drift_note"), entry["id"]
        assert entry.get("frozen_file_sha256"), entry["id"]


def test_the_digest_standing_in_for_a_live_listing_matches_the_frozen_file() -> None:
    """``frozen_file_sha256`` is the digest of the listing kept in ``data/``."""
    entry = next(e for e in SOURCES if e["id"] == "mlperf-nvidia-systems")
    frozen = (DATA / entry["frozen_file"]).read_bytes()
    assert hashlib.sha256(frozen).hexdigest() == entry["frozen_file_sha256"]
