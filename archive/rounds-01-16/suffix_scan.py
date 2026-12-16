"""Reproduce the suffix and finite-range checks for oeis-a252482.R1.H1."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
source = (ROOT / "reduction.lean").read_text()
classes = [int(token) for token in re.search(r"def H1.*?\(\[(.*?)\]", source)[1].split(",")]
assert len(classes) == len(set(classes)) == 91
live = classes
period = 500
rows = []
settled_five = []
for digits in range(4, 10):
    modulus = 10 ** digits
    assert pow(12, 27 + period, modulus) == pow(12, 27, modulus)
    survivors = []
    for residue in live:
        exponent = residue if residue >= 27 else residue + period
        tail = pow(12, exponent, modulus)
        if "0" not in f"{tail:0{digits}d}":
            survivors.append(residue)
        elif digits == 5:
            settled_five.append(residue)
    rows.append(
        dict(digits=digits, period=period, tested=len(live),
             surviving=len(survivors), example=survivors[0])
    )
    live = [residue + j * period for residue in survivors for j in range(5)]
    period *= 5
assert len(settled_five) == 52

sys.set_int_max_str_digits(0)
power = 12 ** 26
checked = 0
for n in range(27, 3001):
    power *= 12
    if n % 500 in classes:
        assert "0" in str(power), n
        checked += 1
print(json.dumps(dict(suffixes=rows, settled_five=sorted(settled_five),
                      exact_powers_checked=checked), indent=2))
