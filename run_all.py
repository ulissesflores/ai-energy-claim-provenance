"""Single entry point: derive the numbers, run the tests, seal the result.

Runs offline against the frozen evidence in ``data/``. Order matters and is the
contract: the committed seal is verified first, so a changed frozen file stops the run
before anything is rewritten; the derived results are then computed and must equal the
committed ``output/results.json``; the test suite checks them against the values published
in the article; and only a green suite gets sealed again (to the same hash, since nothing
changed). A new version that changes frozen files is sealed with ``--reseal``.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))

from results import build  # noqa: E402

RESULTS = ROOT / "output" / "results.json"


def render(payload: dict) -> str:
    """Serialise the results the way ``output/results.json`` stores them.

    Parameters
    ----------
    payload : dict
        The derived results.

    Returns
    -------
    str
        Canonical JSON text, newline-terminated.
    """
    return json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


def write_results(reseal: bool) -> dict | None:
    """Compute every conjunto and write ``output/results.json`` only when allowed.

    Parameters
    ----------
    reseal : bool
        ``True`` for a new version: the results file is overwritten. ``False``: the freshly
        derived results must equal the committed file, and nothing is written.

    Returns
    -------
    dict or None
        The derived payload, or ``None`` if it differs from the committed file.
    """
    payload = build()
    text = render(payload)
    if not reseal and (not RESULTS.exists() or RESULTS.read_text(encoding="utf-8") != text):
        print(
            "FAIL: derived results differ from output/results.json; use --reseal for a new version."
        )
        return None
    RESULTS.parent.mkdir(exist_ok=True)
    RESULTS.write_text(text, encoding="utf-8")
    return payload


def run_tests() -> int:
    """Run the pytest suite.

    Returns
    -------
    int
        The pytest exit code.
    """
    return subprocess.call([sys.executable, "-m", "pytest", "-q"], cwd=ROOT)


def main() -> int:
    """Run verify, results, tests and provenance in order.

    Returns
    -------
    int
        Process exit code; non-zero if any stage fails.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reseal",
        action="store_true",
        help="new version: skip the check of the committed seal and rewrite results and seal",
    )
    args = parser.parse_args()
    if not args.reseal:
        code = subprocess.call([sys.executable, "make_provenance.py", "--verify"], cwd=ROOT)
        if code != 0:
            print("FAIL: a sealed file changed; use --reseal only for a new version.")
            return code
    payload = write_results(args.reseal)
    if payload is None:
        return 1
    print(f"results written: {RESULTS} ({len(payload)} conjuntos)")

    code = run_tests()
    if code != 0:
        print("FAIL: test suite red; provenance not rebuilt.")
        return code

    return subprocess.call([sys.executable, "make_provenance.py"], cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main())
