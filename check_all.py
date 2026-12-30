"""Replay the finite checks and exact certificates. Python 3.11+; standard library only."""
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SUITES = [
    ("bounded-jumps", "verify.py"),
    ("bounded-jumps", "verify_window.py"),
    ("bounded-jumps", "verify_quarter.py"),
    ("bounded-jumps", "verify_wall.py"),
    ("bounded-jumps", "verify_dyck_gap.py"),
    ("graph", "verify.py", "--through", "11"),
    ("graph", "verify_unimodality.py", "--through", "11"),
    ("graph", "verify_pairs.py"),
    ("graph", "verify_roots.py", "--through", "11"),
    ("graph", "verify_connected.py", "--through", "8"),
    ("graph", "verify_residues.py"),
    ("oeis", "verify.py"),
    ("oeis", "certify_poles.py"),
    ("oeis", "compare_terms.py"),
    ("identities", "verify.py"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jumps", action="store_true", help="Run only the five largest-jump suites.")
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        sys.exit("Use Python 3.11 or later.")
    if not __debug__:
        sys.exit("Assertions are required. Run without -O.")
    tests = [row for row in SUITES if not args.jumps or row[0] == "bounded-jumps"]
    print("Finite checks and certificates | 29 December 2026")
    for i, (folder, program, *options) in enumerate(tests, 1):
        command = " ".join([folder + "/" + program, *options])
        print(f"\n[{i:02d}/{len(tests):02d}] {command}", flush=True)
        subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", program, *options],
                       cwd=ROOT / folder, check=True)
    print(f"\nPASS  All {len(tests)} check suites completed.")
    print("Finite checks do not establish the general asymptotic estimates.")


if __name__ == "__main__":
    main()
