"""Compare the Fourier row energy, Bloch sum, and smooth phase predictions."""
import cmath
import json
import math


def main():
    pi = math.pi
    b = math.sqrt(3) / 2
    ell = b ** -0.5
    q = math.exp(-pi * b)
    cutoff = 8
    lattice = [
        complex(ell * (i + j / 2), ell * b * j)
        for i in range(-cutoff, cutoff + 1)
        for j in range(-cutoff, cutoff + 1)
    ]
    theta = math.fsum(math.exp(-pi * abs(a)**2) for a in lattice)
    kappa = pi**4 * math.fsum(
        abs(a)**4 * math.exp(-pi * abs(a)**2) for a in lattice
    ) - pi**2 * theta
    stiffness = math.sqrt(b) * math.fsum(
        (-1)**(n*r + 1) * q**(r*r + n*n) * (n*r)**2
        for r in range(-cutoff, cutoff + 1) for n in range(1, cutoff + 1)
    )
    wave_limit = kappa * ell**4
    assert abs(wave_limit - (2*pi)**4 * stiffness) < 1e-11
    amp = 0.5
    results = []
    for m in (8, 16, 32, 64):
        t = ell * complex(0.5, b) / m
        weights = [math.exp(-pi * abs(a+t)**2) for a in lattice]
        cos_sum = sum(
            z * cmath.exp(2j*pi*(a.conjugate()*t).imag)
            for a, z in zip(lattice, weights)
        )
        bloch = 4 * math.fsum(weights) - 2 * theta - 2 * abs(cos_sum)
        wave = math.sqrt(b) * math.fsum(
            (-1)**(n*r+1) * q**(n*n+r*r) * 16
            * math.sin(pi*n/m)**2 * math.sin(pi*r/m)**2
            for r in range(-cutoff, cutoff + 1) for n in range(1, cutoff + 1)
        )
        assert abs(bloch-wave) < 1e-13
        roots = [cmath.exp(-2j*pi*k/m) for k in range(m)]
        f = [cmath.exp(1j*amp*math.cos(2*pi*k/m)) for k in range(m)]
        contributions = []
        for r in range(-cutoff, cutoff + 1):
            def weight(x):
                return math.exp(-3*pi*r*r/(4*b)) * math.fsum(
                    math.exp(-pi*(h+x-r/2)**2/b)
                    for h in range(-2*cutoff, 2*cutoff+1)
                )
            F = [f[j] * f[(j-r) % m].conjugate() for j in range(m)]
            for k in range(1, m):
                coeff = sum(z * roots[(k*j) % m] for j,z in enumerate(F)) / m
                contributions.append((weight(k/m)-weight(0))*abs(coeff)**2)
        scaled = m**4 * math.fsum(contributions)
        results.append(dict(m=m, scaled_deficit=scaled, scaled_stiffness=m**4*wave,
                            bloch_symbol_abs_difference=abs(wave-bloch)))
    limit = wave_limit * amp**2 / 2
    errors = [abs(row["scaled_deficit"]-limit) for row in results]
    assert all(a > b1 for a, b1 in zip(errors,errors[1:]))
    print(json.dumps(dict(cutoff=cutoff, amplitude=amp, wave_limit=wave_limit,
                          smooth_limit=limit, C2_over_gn2=kappa/(8*pi**2),
                          rows=results), indent=2))


if __name__ == "__main__":
    main()
