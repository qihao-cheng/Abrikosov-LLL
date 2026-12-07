"""Bulk theta sum and strain cost for a coherently aligned surface layer."""
import json
import math
from pathlib import Path
import time


def theta(stretch, cutoff):
    ell = math.sqrt(2 / math.sqrt(3))
    return math.fsum(math.exp(-math.pi * ell**2 * (
        stretch**2 * (p + q / 2)**2 + 3*q*q / (4*stretch**2)))
        for p in range(-cutoff, cutoff+1) for q in range(-cutoff, cutoff+1))


def main():
    start = time.monotonic()
    unstrained = theta(1, 12)
    cases = []
    for M, m in [(4,7), (7,12), (15,26), (56,97)]:
        s = M * math.sqrt(3) / m
        values = [theta(s, n) for n in (6, 9, 12)]
        beta = values[-1]
        cases.append(dict(M=M, m=m, stretch=s, beta=beta, cutoff_check=values,
                          bulk_cost=unstrained * (beta-unstrained) / (2*beta),
                          strained_row_spacing=1/(s * math.sqrt(2/math.sqrt(3)))))
    out = dict(theta_unstrained=unstrained, cases=cases, seed=None,
               elapsed_seconds=time.monotonic()-start)
    Path(__file__).with_name("commensuration.json").write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
