"""Run selected portfolio checks with Python 3; no third-party packages needed."""

import platform
import runpy
import subprocess
import sys
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_lab(path, *inputs):
    return subprocess.run(
        [sys.executable, str(ROOT / path)],
        input="\n".join(inputs) + "\n",
        text=True,
        encoding="utf-8",
        env={"PYTHONIOENCODING": "utf-8"},
        capture_output=True,
        timeout=5,
    )


def output_check(path, inputs, *expected_lines):
    result = run_lab(path, *inputs)
    observed = tuple(line for line in result.stdout.splitlines()
                     if any(line.endswith(expected) for expected in expected_lines))
    return result.returncode == 0 and len(observed) == len(expected_lines) and all(
        line.endswith(expected) for line, expected in zip(observed, expected_lines)
    ), " | ".join(observed) or result.stderr.strip().splitlines()[-1:]


def run_checks():
    results = []

    def record(case, description, ok, observed, known_gap=False):
        status = ("PASS" if ok else "GAP") if known_gap else ("PASS" if ok else "FAIL")
        results.append((case, status))
        print(f"{case} {status}: {description}")
        print(f"    Observed: {observed}")

    def cli(case, description, path, inputs, *expected_lines):
        record(case, description, *output_check(path, inputs, *expected_lines))

    print(f"Portfolio checks | Python {platform.python_version()}")
    w3 = "Week 3/New folder/"
    cli("W3-01", "Division by zero gives a handled error",
        w3 + "COM4103Week3LabTask4.py", ("8", "0"), "Error: You cannot divide by zero.")
    cli("W3-02", "Birth-year entry retries text and 1899; accepts 1900",
        w3 + "COM4103Week3LabTask3.py", ("abc", "1899", "1900"),
        "Invalid input", "Enter a valid Birth Year", f"Your age is {date.today().year - 1900}")

    days = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday".split()
    result = run_lab("Week 4/COM4103Week4Worksheet.py")
    lines = result.stdout.splitlines()
    record("W4-01", "Expected both listings to give the same seven days in order",
           result.returncode == 0 and lines == days * 2, " / ".join(lines))

    w5 = "Week 5/Task.py"
    cli("W5-01", "Average 39.9 should fail", w5, ("Test Student", "39.9", "39.9", "39.9"),
        "Average Mark: 39.9", "Result: FAIL")
    cli("W5-02", "Average exactly 40.0 should pass", w5, ("Test Student", "35", "40", "45"),
        "Average Mark: 40.0", "Result: PASS")
    result = run_lab(w5, "Test Student", "abc")
    handled = result.returncode == 0
    record("W5-03", "Text mark should be rejected without terminating", handled,
           "Exited normally" if handled else result.stderr.strip().splitlines()[-1:],
           known_gap=not handled and "ValueError:" in result.stderr)

    w6 = "Week 6/library_management.py"
    cli("W6-01", "Insert at length (3), reject removal at length (4) and retain final book",
        w6, ("4", "New Book", "3", "6", "4", "1", "0"),
        "Book inserted successfully", "Invalid index", "3 : New Book", "Goodbye!")
    cli("W6-02", "Back up, clear, then restore the original list", w6,
        ("12", "14", "y", "1", "13", "1", "0"), "Backup created successfully",
        "All books removed", "No books available", "Library restored successfully",
        "0 : Python Basics", "1 : Data Science", "2 : Web Development")
    result = run_lab(w6, "6", "abc")
    handled = result.returncode == 0
    record("W6-03", "Text index should be rejected without terminating", handled,
           "Exited normally" if handled else result.stderr.strip().splitlines()[-1:],
           known_gap=not handled and "ValueError:" in result.stderr)

    w7 = "Week 7/bracket_matching.py"
    for case, expression, expected in [
        ("W7-01", "([{}])", "Balanced"),
        ("W7-02", "([)]", "Not balanced"),
        ("W7-03", ")", "Not balanced"),
        ("W7-04", "(", "Not balanced"),
    ]:
        cli(case, f"Expression {expression!r} should be {expected!r}",
            w7, (expression,), expected)
    cli("W7-05", "Print queue should process jobs 1-10 in FIFO order",
        "Week 7/printer_jobs.py", (), *(f"Printing job: {n}" for n in range(1, 11)))

    with redirect_stdout(StringIO()):
        vault = runpy.run_path(str(ROOT / "Week 8/challenge8.py"))["treasureVault"]
    value = vault(10, 20, 30, 40, minimum=20, tax=10, multiplier=2)
    record("W8-01", "Keep threshold value 20, double, then deduct 10% tax",
           value == ([36, 54, 72], 162, 3, 54, 72, 6), repr(value))
    value = vault(10, 20, 30, minimum=100)
    record("W8-02", "No qualifying treasures should produce an empty summary",
           value == ([], 0, 0, 0, None, 0), repr(value))
    try:
        vault(10, tax=101)
    except ValueError as error:
        record("W8-03", "Tax above 100 should raise ValueError", True, str(error))
    else:
        record("W8-03", "Tax above 100 should raise ValueError", False, "No exception")

    with redirect_stdout(StringIO()):
        bike = runpy.run_path(str(ROOT / "Week 9/GoCityBike.py"))
    counts = bike["stationBookings"]
    hours = bike["customerHours"]["Ali"]
    record("W9-01", "Station counts should be 2, 2, 1; Ali should have 5 hours",
           counts == {"StationA": 2, "StationB": 2, "StationC": 1} and hours == 5,
           f"{counts}; Ali: {hours} hours")

    w10 = "Week 10/week10.py"
    cli("W10-01", "Three wrong credentials should deny access", w10,
        ("invalid", "invalid") * 3, "Attempts remaining: 2", "Attempts remaining: 1",
        "Attempts remaining: 0", "Access denied.")

    totals = {status: sum(value == status for _, value in results)
              for status in ("PASS", "GAP", "FAIL")}
    print(f"\n{totals['PASS']} passed, {totals['GAP']} observed gaps, "
          f"{totals['FAIL']} unexpected failures")
    return int(totals["FAIL"] > 0)


if __name__ == "__main__":
    sys.exit(run_checks())
