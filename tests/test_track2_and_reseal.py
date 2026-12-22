"""Track 2 keeps what it did not create and fails on drift; ``run_all.py`` refuses changes."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import fetch_sources

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def clean_drift(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """Give each test its own empty drift list."""
    drifted: list[str] = []
    monkeypatch.setattr(fetch_sources, "DRIFTED", drifted)
    return drifted


def test_an_unexpected_digest_change_is_remembered(clean_drift: list[str]) -> None:
    """A source that is not marked as drifting by design must fail the run."""
    note = fetch_sources.digest_note({"id": "x", "sha256": "a" * 64}, "b" * 64)
    assert "DRIFTED" in note
    assert clean_drift == ["x"]


def test_an_expected_drift_and_a_live_endpoint_do_not_fail(clean_drift: list[str]) -> None:
    """The EIA series drifts by design and a live listing has no digest to compare."""
    expected = {"id": "eia", "sha256": "a" * 64, "drift_expected": True}
    assert "as expected" in fetch_sources.digest_note(expected, "b" * 64)
    assert "live endpoint" in fetch_sources.digest_note({"id": "gh", "sha256": None}, "b" * 64)
    assert clean_drift == []


def test_a_run_with_unexpected_drift_exits_with_one(
    monkeypatch: pytest.MonkeyPatch, clean_drift: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    """Every check may pass and the run still fails if a digest changed without being expected."""

    def drifting_check() -> bool:
        """Pass, but record an unexpected digest change on the way."""
        clean_drift.append("mlperf-v6.0")
        return True

    monkeypatch.setattr(fetch_sources, "CHECKS", (("drifting", drifting_check),))
    monkeypatch.setattr(sys, "argv", ["fetch_sources.py"])
    assert fetch_sources.main() == 1
    assert "the publisher changed mlperf-v6.0" in capsys.readouterr().out


def test_the_default_run_leaves_an_existing_sources_folder_alone(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, clean_drift: list[str]
) -> None:
    """The old run deleted ``sources/`` whole; the new one never touches it unless ``--keep``."""
    existing = tmp_path / "sources"
    existing.mkdir()
    (existing / "mine.txt").write_text("keep me", encoding="utf-8")
    monkeypatch.setattr(fetch_sources, "SOURCES", existing)
    monkeypatch.setattr(fetch_sources, "CHECKS", ())
    monkeypatch.setattr(sys, "argv", ["fetch_sources.py"])
    assert fetch_sources.main() == 0
    assert (existing / "mine.txt").read_text(encoding="utf-8") == "keep me"
    monkeypatch.setattr(sys, "argv", ["fetch_sources.py", "--keep"])
    assert fetch_sources.main() == 0
    assert (existing / "mine.txt").exists()


def test_a_revised_eia_month_is_reported_with_its_effect_and_a_missing_one_fails() -> None:
    """The effect line compares the 2020 to 2025 variation on the frozen and on the live series."""
    frozen = {f"{y}-{m:02d}": "10.0" for y in (2020, 2025) for m in range(1, 13)}
    live = dict(frozen)
    live["2025-04"] = "12.0"
    line = fetch_sources._eia_effect(frozen, live)
    assert line.startswith("2020 to 2025: frozen 0.00%, live 1.67%")
    assert "cannot compute" in fetch_sources._eia_effect(frozen, {"2020-01": "10.0"})


def _copy_of_the_repository(destination: Path) -> Path:
    """Copy the working tree without history or caches, to break it safely."""
    target = destination / "repo"
    shutil.copytree(
        ROOT,
        target,
        ignore=shutil.ignore_patterns(
            ".git", "__pycache__", ".pytest_cache", ".ruff_cache", "sources"
        ),
    )
    return target


def _run(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """Run a script of the copied repository in isolated mode and capture its output."""
    return subprocess.run(
        [sys.executable, "-I", *args], cwd=repo, capture_output=True, text=True, check=False
    )


def test_run_all_stops_before_writing_when_a_sealed_file_changed(tmp_path: Path) -> None:
    """One extra byte in a frozen data file: exit non-zero, nothing rewritten."""
    repo = _copy_of_the_repository(tmp_path)
    assert _run(repo, "make_provenance.py").returncode == 0  # seal the copy as it is now
    assert _run(repo, "make_provenance.py", "--verify").returncode == 0
    before = (repo / "output" / "results.json").read_bytes()
    with (repo / "data" / "pjm_auctions.json").open("a", encoding="utf-8") as handle:
        handle.write(" ")
    result = _run(repo, "run_all.py")
    assert result.returncode != 0
    assert "a sealed file changed" in result.stdout
    assert (repo / "output" / "results.json").read_bytes() == before


def test_run_all_refuses_results_that_differ_from_the_committed_file(tmp_path: Path) -> None:
    """Even with a consistent seal, hand-edited results are not accepted and re-sealed."""
    repo = _copy_of_the_repository(tmp_path)
    results = repo / "output" / "results.json"
    results.write_text(
        results.read_text(encoding="utf-8").replace("122", "123", 1), encoding="utf-8"
    )
    assert _run(repo, "make_provenance.py").returncode == 0
    edited = results.read_bytes()
    result = _run(repo, "run_all.py")
    assert result.returncode == 1
    assert "derived results differ" in result.stdout
    assert results.read_bytes() == edited
