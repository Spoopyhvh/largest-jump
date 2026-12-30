"""Replay the finite checks for the two papers. Python 3.11+; standard library only."""
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SUITES = {
    "1": [
        "conjectures-1-2/verify.py",
    ],
    "2": [
        "question-3/verify_window.py",
        "question-3/verify_quarter.py",
        "question-3/verify_wall.py",
    ],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--paper", choices=sorted(SUITES), help="Run a single paper's checks.")
    group.add_argument("--jumps", action="store_true", help="Run all permutation checks (default).")
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        sys.exit("Use Python 3.11 or later.")
    if not __debug__:
        sys.exit("Assertions are required. Run without -O.")
    tests = SUITES[args.paper] if args.paper else [test for group in SUITES.values() for test in group]
    print("Largest adjacent jump | Finite checks")
    for i, test in enumerate(tests, 1):
        program = ROOT / "papers" / test
        print(f"\n[{i:02d}/{len(tests):02d}] papers/{test}", flush=True)
        subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", program.name],
                       cwd=program.parent, check=True)
    print(f"\nPASS  Completed {len(tests)} of {len(tests)} selected checks.")
    print("Finite checks do not establish the general asymptotic estimates.")


if __name__ == "__main__":
    main()
