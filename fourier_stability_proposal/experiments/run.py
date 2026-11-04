"""Generate the Gaussian-energy and diffraction tables. No external packages."""

import csv
import json
from math import ceil, cos, cosh, exp, fsum, log, log10, pi, sin, sinh, sqrt
from pathlib import Path
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
B = sqrt(3) / 2
STEP = 1 / sqrt(B)
ALPHAS = (1, 2, 4)
AMPLITUDES = (0.001, 0.002, 0.005, 0.010, 0.020, 0.040)
CUTOFF = 24
INDICES = range(-CUTOFF, CUTOFF + 1)
RESIDUES = {0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31}


def direct(m, n):
    return STEP * (m + n / 2), STEP * B * n


def reciprocal(u, v):
    return sqrt(B) * u, STEP * (v - u / 2)


def table(name, rows):
    with (OUT / name).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def lattice_strain(alpha, t):
    ax, ay = exp(2 * t), exp(-2 * t)
    a = pi * alpha
    primal, dual = [], []
    for m in INDICES:
        for n in INDICES:
            x, y = direct(m, n)
            if m or n:
                primal.append(exp(-a * (ax * x*x + ay * y*y)))
            gx, gy = reciprocal(m, n)
            dual.append(exp(-pi / alpha * (ay * gx*gx + ax * gy*gy)))
    return fsum(primal), fsum(dual) / alpha - 1


def strain_coefficient(alpha):
    terms = []
    for m in INDICES:
        for n in INDICES:
            x, y = direct(m, n)
            u = pi * alpha * (x*x + y*y)
            terms.append(exp(-u) * (u*u - 2*u))
    return fsum(terms)


def first_shell_width(t):
    # Use the actual reciprocal vectors rather than substituting the formula.
    nodes = ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))
    shift_sq = []
    for m, n in nodes:
        gx, gy = reciprocal(m, n)
        s = B * (exp(-2*t)*gx*gx + exp(2*t)*gy*gy)
        shift_sq.append((s - 1)**2)
    measured = sqrt(fsum(shift_sq) / len(nodes))
    predicted = sqrt((cosh(2*t) - 1)**2 + sinh(2*t)**2 / 2)
    assert abs(measured - predicted) < 1e-14
    return measured


def strain_trial():
    rows, coefficients = [], {}
    for alpha in ALPHAS:
        reference, dual_reference = lattice_strain(alpha, 0)
        assert abs(reference - dual_reference) < 2e-14
        coefficient = strain_coefficient(alpha)
        coefficients[str(alpha)] = coefficient
        for t in AMPLITUDES:
            plus, dual_plus = lattice_strain(alpha, t)
            minus, dual_minus = lattice_strain(alpha, -t)
            residual = max(abs(plus - dual_plus), abs(minus - dual_minus))
            delta = plus - reference
            centered = (plus + minus - 2*reference) / (2*t*t)
            width = first_shell_width(t)
            assert delta > 0 and residual < 2e-14
            if t == AMPLITUDES[0]:
                assert abs(centered/coefficient - 1) < 1e-4
            rows.append(dict(alpha=alpha, t=t, energy=plus, energy_dual=dual_plus,
                             delta=delta, rms_s=width, rms_per_sqrt_delta=width/sqrt(delta),
                             centered_delta_per_t2=centered, dual_residual=residual))
    return rows, coefficients


def two_site_sums(h, real_kernel, fourier_kernel, skip_forward):
    # Define the displacement direction as the unit vector parallel to g1.
    ex, ey = B, -0.5
    primal, dual = [], []
    for m in INDICES:
        for n in INDICES:
            x, y = direct(m, n)
            if m % 2:
                for sign in (-1, 1):
                    dx, dy = x + sign*2*h*ex, y + sign*2*h*ey
                    primal.append(0.5 * real_kernel(dx*dx + dy*dy))
            elif m or n:
                primal.append(real_kernel(x*x + y*y))
            if skip_forward and m == n == 0:
                continue
            gx, gy = reciprocal(m/2, n)
            phase = 2*pi*h*(gx*ex + gy*ey)
            intensity = (sin(phase) if m % 2 else cos(phase))**2
            dual.append(intensity * fourier_kernel(gx*gx + gy*gy))
    return fsum(primal), fsum(dual)


def two_site(alpha, h):
    direct_energy, dual_with_self = two_site_sums(
        h, lambda q: exp(-pi*alpha*q),
        lambda q: exp(-pi*q/alpha) / alpha, False)
    return direct_energy, dual_with_self - 1


def nonsharp_check():
    alpha, beta, v, h = 1, 2, 0.5, 0.01

    def slacks(displacement):
        return two_site_sums(
            displacement,
            lambda q: exp(-pi*alpha*q) - v*exp(-pi*beta*q),
            lambda q: v/beta*exp(-pi*q/beta), True)

    real_ref, fourier_ref = slacks(0)
    real_h, fourier_h = slacks(h)
    e_ref, _ = two_site(alpha, 0)
    e_h, _ = two_site(alpha, h)
    delta = e_h - e_ref
    excess_from_slacks = (real_h - real_ref) + (fourier_h - fourier_ref)
    residual = abs(excess_from_slacks - delta)
    forward_minus_self = v/beta - v
    assert min(real_ref, fourier_ref, real_h, fourier_h) > 0
    assert max(abs(e_ref - (real_ref + fourier_ref + forward_minus_self)),
               abs(e_h - (real_h + fourier_h + forward_minus_self)),
               residual) < 2e-14
    return dict(alpha=alpha, beta=beta, v=v, h=h, real_A=real_ref, fourier_A=fourier_ref,
                real_h=real_h, fourier_h=fourier_h, forward_minus_self=forward_minus_self,
                delta=delta, delta_from_slacks=excess_from_slacks,
                absolute_residual=residual)


def satellite_coefficient(alpha):
    a = pi * alpha
    terms = []
    for m in INDICES:
        if m % 2:
            for n in INDICES:
                x, y = direct(m, n)
                projection = x*B - y/2
                terms.append(exp(-a*(x*x + y*y)) *
                             (8*a*a*projection**2 - 4*a))
    return fsum(terms)


def satellite_trial():
    rows, coefficients = [], {}
    for alpha in ALPHAS:
        reference, dual_reference = two_site(alpha, 0)
        assert abs(reference - dual_reference) < 2e-14
        assert abs(reference - lattice_strain(alpha, 0)[0]) < 2e-14
        coefficient = satellite_coefficient(alpha)
        coefficients[str(alpha)] = coefficient
        for h in AMPLITUDES:
            energy, dual_energy = two_site(alpha, h)
            delta = energy - reference
            intensity = sin(pi * h / sqrt(B))**2
            residual = abs(energy - dual_energy)
            assert delta > 0 and residual < 2e-14
            if h == AMPLITUDES[0]:
                assert abs(delta / (h*h*coefficient) - 1) < 3e-4
            rows.append(dict(alpha=alpha, h=h, energy=energy, energy_dual=dual_energy,
                             delta=delta, satellite_s=0.25, single_atom_weight=intensity,
                             weight_per_delta=intensity/delta, dual_residual=residual))
    return rows, coefficients


def false_nodes(limit):
    radius = ceil(sqrt(4*limit/3))
    represented = {m*m + m*n + n*n for m in range(-radius, radius+1)
                   for n in range(-radius, radius+1)}
    false = [i for i in range(1, limit+1) if i % 36 in RESIDUES and i not in represented]
    assert false[:3] == [40, 45, 55]
    assert all(i % 36 in RESIDUES for i in represented if 1 <= i <= limit)
    return false


def false_shell_trial():
    """Choose the reciprocal principal axis along the norm-39 vector (7, 2)."""
    gx, gy = reciprocal(7, 2)
    norm = sqrt(gx*gx + gy*gy)
    ex, ey = gx/norm, gy/norm
    stretch_sq = 40/39

    def transformed_sq(x, y, parallel_sq):
        return parallel_sq*(x*ex + y*ey)**2 + (-x*ey + y*ex)**2/parallel_sq

    assert abs(B*transformed_sq(gx, gy, stretch_sq) - 40) < 3e-14
    rows = []
    for alpha in ALPHAS:
        reference, dual_reference = lattice_strain(alpha, 0)
        primal, dual = [], []
        for m in INDICES:
            for n in INDICES:
                x, y = direct(m, n)
                if m or n:
                    q = transformed_sq(x, y, 1/stretch_sq)
                    primal.append(exp(-pi*alpha*q))
                x, y = reciprocal(m, n)
                q = transformed_sq(x, y, stretch_sq)
                dual.append(exp(-pi*q/alpha))
        energy = fsum(primal)
        dual_energy = fsum(dual)/alpha - 1
        delta = energy - reference
        dual_delta = dual_energy - dual_reference
        assert delta > 0 and abs(delta-dual_delta) < 2e-14
        rows.append(dict(alpha=alpha, energy_A=reference, energy_L=energy,
                         delta_L=delta, delta_L_dual=dual_delta,
                         absolute_gap_residual=abs(delta-dual_delta),
                         false_shell_atoms_L=2, weight_over_mixture_excess=2/delta))
    table("false-shell.csv", rows)
    return rows


def scaling_figure():
    """Read the two alpha=1 CSV series and write a print-sized vector figure."""
    root = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="1000",
                      height="284", viewBox="0 0 1000 284", role="img")
    ET.SubElement(root, "title").text = "Gaussian energy excess and radial diffraction"
    ET.SubElement(root, "desc").text = (
        "Six measured amplitudes at alpha=1. The RMS shift of the first shell "
        "follows a square-root law. The mass of a fixed satellite follows a linear law.")
    ET.SubElement(root, "rect", width="1000", height="284", fill="#ffffff")
    group = ET.SubElement(root, "g", {"font-family": "DejaVu Sans, Arial, sans-serif",
                                      "fill": "#213341"})

    def line(x1, y1, x2, y2, color, width=1, dashed=False):
        attrs = dict(x1=str(x1), y1=str(y1), x2=str(x2), y2=str(y2), stroke=color)
        attrs["stroke-width"] = str(width)
        if dashed:
            attrs["stroke-dasharray"] = "7 5"
        ET.SubElement(group, "line", attrs)

    def label(x, y, value, size=16, anchor="start", bold=False, rotated=False):
        attrs = {"x": str(x), "y": str(y), "font-size": str(size), "text-anchor": anchor}
        if bold:
            attrs["font-weight"] = "bold"
        if rotated:
            attrs["transform"] = f"rotate(-90 {x} {y})"
        ET.SubElement(group, "text", attrs).text = value

    superscript = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    panels = (
        ("A", "Strained lattice", "strain.csv", "rms_s", "First-shell RMS shift in s",
         0.5, "slope ½", -3.35, -0.9, "#20617e"),
        ("B", "Two-point basis", "satellites.csv", "single_atom_weight",
         "Atom weight at s = ¼", 1.0, "slope 1", -5.40, -1.51, "#a34431"),
    )
    for panel, spec in enumerate(panels):
        letter, name, source, field, axis, exponent, guide, ylo, yhi, color = spec
        with (OUT / source).open(encoding="utf-8", newline="") as stream:
            points = [(float(row["delta"]), float(row[field])) for row in csv.DictReader(stream)
                      if int(row["alpha"]) == 1]
        left, right = 82 + 500*panel, 479 + 500*panel
        top, bottom = 43, 211
        xlo, xhi = -6.30, -1.83

        def px(log_x):
            return left + (right-left)*(log_x-xlo)/(xhi-xlo)

        def py(log_y):
            return bottom - (bottom-top)*(log_y-ylo)/(yhi-ylo)

        label(left-11, 25, letter, 21, anchor="end", bold=True)
        label(left+4, 25, name, 21, bold=True)
        for tick in range(-6, -1):
            x = px(tick)
            line(x, top, x, bottom, "#dbe2e6")
            label(x, 237, "10"+str(tick).translate(superscript), 17, "middle")
        for tick in range(ceil(ylo), int(yhi)):
            y = py(tick)
            line(left, y, right, y, "#dbe2e6")
            label(left-8, y+5, "10"+str(tick).translate(superscript), 17, "end")
        line(left, top, left, bottom, "#586d79", 1.5)
        line(left, bottom, right, bottom, "#586d79", 1.5)
        label(left-53, (top+bottom)/2, axis, 17, "middle", rotated=True)
        label((left+right)/2, 266, "Energy excess δ", 18, "middle")
        line(left+13, top+18, left+46, top+18, "#687984", 2.5, dashed=True)
        label(left+54, top+24, guide, 16)

        first_x, first_y = points[0]
        last_x, _ = points[-1]
        baseline = 0.55*first_y
        line(px(log10(first_x)), py(log10(baseline)),
             px(log10(last_x)), py(log10(baseline*(last_x/first_x)**exponent)),
             "#687984", 2.5, dashed=True)
        coords = [(px(log10(x)), py(log10(y))) for x, y in points]
        ET.SubElement(group, "polyline", {"points": " ".join(f"{x:.3f},{y:.3f}" for x, y in coords),
                                          "fill": "none", "stroke": color, "stroke-width": "2.6"})
        for x, y in coords:
            ET.SubElement(group, "circle", cx=f"{x:.3f}", cy=f"{y:.3f}", r="5.2",
                          fill=color, stroke="#ffffff", **{"stroke-width": "1.3"})
    ET.indent(root)
    ET.ElementTree(root).write(OUT / "scaling.svg", encoding="utf-8", xml_declaration=True)


def main():
    strain, strain_coeff = strain_trial()
    satellite, satellite_coeff = satellite_trial()
    table("strain.csv", strain)
    table("satellites.csv", satellite)
    false_shell_trial()
    scaling_figure()
    slopes = {}
    for alpha in ALPHAS:
        first, second = [r for r in strain if r["alpha"] == alpha][:2]
        slopes[str(alpha)] = (log(second["rms_s"] / first["rms_s"]) /
                              log(second["delta"] / first["delta"]))
    summary = dict(cutoff=CUTOFF, alphas=ALPHAS, amplitudes=AMPLITUDES,
                   strain_quadratic_coefficient=strain_coeff,
                   two_site_quadratic_coefficient=satellite_coeff,
                   rms_vs_excess_log_slope_first_two_amplitudes=slopes,
                   largest_direct_dual_absolute_residual=max(r["dual_residual"]
                                                              for r in strain + satellite),
                   false_nodes_through_165=false_nodes(165),
                   nonsharp_budget=nonsharp_check())
    serialized = json.dumps(summary, indent=2)
    (OUT / "summary.json").write_text(serialized + "\n", encoding="utf-8")
    print(serialized)


if __name__ == "__main__":
    main()
