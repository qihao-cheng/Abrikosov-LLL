"""Reproducible floating-point check; no interval or global matching certificate."""
from __future__ import annotations

import json
import platform
import time
from pathlib import Path

import mpmath as mp


def number(x):
    return mp.nstr(x, mp.mp.dps)


def complex_number(z):
    return {"real": number(mp.re(z)), "imag": number(mp.im(z))}


def context(dps):
    mp.mp.dps = dps
    a = mp.sqrt(2 / mp.sqrt(3))
    tau = mp.exp(mp.j * mp.pi / 3)
    q = mp.exp(mp.j * mp.pi * tau)
    z0 = a * (1 + tau) / 2
    eta = 1 / mp.sqrt(2)

    def f0(z):
        return mp.exp(mp.pi * z * z / 2) * mp.jtheta(3, mp.pi * z / a, q)

    def f0_series(z, cutoff=12):
        return mp.exp(mp.pi * z * z / 2) * mp.fsum(
            mp.exp(mp.j * mp.pi * tau * k * k + 2 * mp.j * mp.pi * k * z / a)
            for k in range(-cutoff, cutoff + 1)
        )

    return a, tau, z0, eta, f0, f0_series


def solve(m, numerator, dps=40, cutoff=20):
    a, tau, z0, eta, f0, f0_series = context(dps)
    theta = mp.mpf(numerator) / 4
    h = -a * tau / m
    phiprime = -2 * mp.pi * eta * mp.sin(2 * mp.pi * theta)
    prediction = h * phiprime / (2 * mp.pi)
    terms = [
        (b * h, mp.j ** b * mp.besselj(b, eta) * mp.exp(2 * mp.pi * mp.j * b * theta))
        for b in range(-cutoff, cutoff + 1)
    ]

    def evaluate(z, base=f0):
        return mp.fsum(
            coefficient * mp.exp(mp.pi * z * mp.conj(w) - mp.pi * abs(w) ** 2 / 2) * base(z - w)
            for w, coefficient in terms
        )

    start = time.perf_counter()
    tolerance = mp.mpf(10) ** -(dps - 10)
    guess = z0 + prediction
    root = mp.findroot(evaluate, (guess, guess + mp.mpf("0.0001") * (1 + mp.j)),
                       tol=tolerance, maxsteps=40)
    derivative = mp.diff(evaluate, root)
    residual = abs(evaluate(root))
    shift = root - z0
    remainder = shift - prediction
    series_difference = abs(evaluate(root, f0_series) - evaluate(root))
    phase_sum = mp.fsum(coefficient for _, coefficient in terms)
    exact_phase = mp.exp(mp.j * eta * mp.cos(2 * mp.pi * theta))
    linear_moment = mp.fsum((w / h) * coefficient for w, coefficient in terms)
    exact_moment = phiprime / (2 * mp.pi) * exact_phase
    return {
        "m": m, "theta_numerator_over_4": numerator, "digits": dps, "b_cutoff": cutoff,
        "root": complex_number(root), "shift": complex_number(shift),
        "prediction": complex_number(prediction), "remainder": complex_number(remainder),
        "abs_shift": number(abs(shift)), "m_abs_shift": number(m * abs(shift)),
        "abs_remainder": number(abs(remainder)), "m2_abs_remainder": number(m * m * abs(remainder)),
        "root_residual": number(residual), "abs_derivative": number(abs(derivative)),
        "residual_over_derivative": number(residual / abs(derivative)),
        "manual_theta_root_value_difference": number(series_difference),
        "phase_fourier_sum_error": number(abs(phase_sum - exact_phase)),
        "linear_fourier_moment_error": number(abs(linear_moment - exact_moment)),
        "seconds": time.perf_counter() - start,
    }


def parse_complex(value):
    return mp.mpc(value["real"], value["imag"])


def main():
    started = time.perf_counter()
    a, tau, z0, eta, f0, _ = context(60)
    probe = mp.mpc("0.213", "0.137")
    invariants = {}
    for name, w in [("a1", a), ("a2", a * tau)]:
        translated = mp.exp(mp.pi * probe * mp.conj(w) - mp.pi * abs(w) ** 2 / 2) * f0(probe - w)
        invariants[name + "_relative_translation_error"] = number(abs(translated / f0(probe) - 1))
    invariants.update({"base_zero_residual": number(abs(f0(z0))),
                       "base_zero_abs_derivative": number(abs(mp.diff(f0, z0))),
                       "a": number(a), "tau": complex_number(tau), "z0": complex_number(z0),
                       "eta": number(eta)})
    primary = [solve(m, numerator) for m in (8, 16, 32, 64) for numerator in range(4)]
    validation = []
    for m, numerator in [(8, 0), (8, 1), (64, 1), (64, 3)]:
        higher = solve(m, numerator, dps=60, cutoff=20)
        wider = solve(m, numerator, dps=60, cutoff=30)
        baseline = next(row for row in primary if row["m"] == m and row["theta_numerator_over_4"] == numerator)
        validation.append({
            "m": m, "theta_numerator_over_4": numerator,
            "precision_root_difference": number(abs(parse_complex(higher["root"]) - parse_complex(baseline["root"]))),
            "cutoff_root_difference": number(abs(parse_complex(higher["root"]) - parse_complex(wider["root"]))),
            "higher_precision": higher, "wider_cutoff": wider,
        })
    # Compare two opposite phase slices. This does not certify a global assignment.
    opposite = []
    for m in (8, 16, 32, 64):
        r1 = next(r for r in primary if r["m"] == m and r["theta_numerator_over_4"] == 1)
        r3 = next(r for r in primary if r["m"] == m and r["theta_numerator_over_4"] == 3)
        separation = abs(parse_complex(r1["shift"]) - parse_complex(r3["shift"]))
        opposite.append({"m": m, "opposite_shift_separation": number(separation),
                         "m_times_separation": number(m * separation),
                         "half_separation_translation_obstruction": number(separation / 2)})
    result = {"evidence_level": "numerical-evidence", "python": platform.python_version(),
              "mpmath": mp.__version__, "invariants": invariants, "primary": primary,
              "validation": validation, "opposite_slices": opposite,
              "total_seconds": time.perf_counter() - started}
    output = Path(__file__).with_name("results.json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("m theta |shift| m*|shift| m^2*|remainder|")
    for row in primary:
        print(row["m"], row["theta_numerator_over_4"] / 4,
              *(mp.nstr(mp.mpf(row[key]), 10) for key in ("abs_shift", "m_abs_shift", "m2_abs_remainder")))
    print("max precision root difference", max(mp.mpf(v["precision_root_difference"]) for v in validation))
    print("max cutoff root difference", max(mp.mpf(v["cutoff_root_difference"]) for v in validation))
    print("seconds", result["total_seconds"])


if __name__ == "__main__":
    main()
