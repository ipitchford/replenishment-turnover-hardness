"""Runs every check and every negative control; writes ../results/NAME.txt; prints ALL PASSED or exits non-zero.
Usage, from this directory: python -I -O run_all.py   (about half a minute; standard library only)."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; OUT = HERE.parent / "results"
SCRIPTS = ["check_subsetsum.py", "check_line.py", "check_schedule.py", "check_tree.py", "check_primes.py", "controls.py"]
def main():
    OUT.mkdir(exist_ok=True); bad = []
    for s in SCRIPTS:
        r = subprocess.run([sys.executable, "-I", "-B", "-O", s], cwd=HERE, capture_output=True, text=True)
        (OUT / (s[:-3] + ".txt")).write_text(r.stdout + r.stderr, encoding="utf-8")
        print(f"{s}: exit {r.returncode}"); print(r.stdout.strip())
        if r.returncode: bad.append(s); print(r.stderr.strip())
    if bad: raise SystemExit("FAILED: " + ", ".join(bad))
    print("ALL PASSED")
if __name__ == "__main__":
    main()
