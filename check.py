"""Score model answers. Usage: python check.py
Reads answers/<model name>/<problem id>.txt (or <problem id>_run2.txt, and so on).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
KEY = json.loads((ROOT / "answer_key.json").read_text(encoding="utf-8"))
# accepted spellings of each unit -> multiplier to the unit in the answer key
UNITS = {
    "MPa": {"mpa": 1, "n/mm2": 1, "gpa": 1e3, "kpa": 1e-3, "pa": 1e-6},
    "kN": {"kn": 1, "n": 1e-3, "mn": 1e3},
    "C": {"c": 1, "degc": 1, "celsius": 1},
    "W/m": {"w/m": 1, "kw/m": 1e3},
    "N": {"n": 1, "kn": 1e3},
    "m/s": {"m/s": 1, "ms-1": 1},
    "%": {"%": 1, "percent": 1, "": 100},
    "": {"": 1, "%": 0.01, "x": 1, "times": 1},
    "mm": {"mm": 1, "cm": 10, "m": 1000},
}

def read_final(text):
    """Return (number, unit text) from the last FINAL line, or None."""
    lines = re.findall(r"^[\s*#>`]*FINAL\s*:(.+)$", text, re.I | re.M)
    if not lines:
        return None
    m = re.match(r"[\s*$=]*([-+]?[\d,]*\.?\d+(?:e[-+]?\d+)?)\s*(.*)$", lines[-1].strip(), re.I)
    return (float(m.group(1).replace(",", "")), m.group(2)) if m else None

def grade(pid, text):
    """Return (passed, reason)."""
    k, final = KEY[pid], read_final(text)
    if final is None:
        return False, "no FINAL line"
    unit = re.sub(r"[\s*`$^°]", "", final[1]).replace("²", "2").rstrip(".").lower()
    if unit not in UNITS[k["unit"]]:
        return False, f"unit not accepted: {final[1]!r}"
    value = final[0] * UNITS[k["unit"]][unit]
    within = lambda target: abs(value - target) <= (
        k["tolerance"] * abs(target) if k["tolerance_type"] == "rel" else k["tolerance"]) + 1e-9
    if within(k["answer"]):
        return True, "correct"
    if within(k["shortcut_answer"]):
        return False, "took the shortcut: " + k["shortcut"]
    return False, f"wrong value: {value:g} {k['unit']}"

def main():
    models = sorted(p for p in (ROOT / "answers").iterdir() if p.is_dir())
    if not models:
        sys.exit("No answers yet. Add answers/<model name>/<problem id>.txt")
    for m in models:
        passed = total = 0
        print(f"\n{m.name}")
        for f in sorted(m.glob("*.txt")):
            pid = re.sub(r"_run\d+$", "", f.stem)
            if pid not in KEY:
                print(f"  skipped {f.name}: unknown problem")
                continue
            ok, why = grade(pid, f.read_text(encoding="utf-8"))
            passed += ok; total += 1
            print(f"  {'PASS' if ok else 'FAIL'}  {f.stem:28s} {why}")
        print(f"  passed {passed} of {total}" if total else "  no answers")

if __name__ == "__main__":
    main()
