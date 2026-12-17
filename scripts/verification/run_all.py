#!/usr/bin/env python3
"""Run the complete Phase 0.1 accounting verification suite.

Usage (from the repository root or this directory):

    python3 scripts/verification/run_all.py

Exits non-zero if any worked example or property test fails. Stdlib only,
deterministic (fixed seed) — the same command always produces the same
results. The full output, with the actual pass/fail lines, is the
verification evidence recorded in docs/audits/ACCOUNTING_VERIFICATION.md.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import property_tests  # noqa: E402
import worked_examples  # noqa: E402


def main() -> int:
    print("== Richy Rich accounting verification (Phase 0.1) ==")
    print("-- Worked examples E1-E33 (docs/architecture/ACCOUNTING_ENGINE.md) --")
    we_pass, we_fail = worked_examples.run()
    print("-- Property tests (invariants over randomised journals) --")
    pt_pass, pt_fail = property_tests.run()
    total_pass = we_pass + pt_pass
    total_fail = we_fail + pt_fail
    print("--")
    print(f"RESULT: {total_pass} passed, {total_fail} failed "
          f"({we_pass}+{pt_pass} examples+properties)")
    if total_fail:
        print("VERIFICATION FAILED")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
